from math import isfinite

from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGINA = """
<!doctype html>
<html lang="es">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Conversor de temperatura</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; padding: 1rem; min-height: 100vh; display: grid;
         place-items: center; background: #edf6f2; color: #173a32;
         font: 1rem system-ui, sans-serif; }
  main { width: min(100%, 28rem); background: white; padding: 2rem;
         border-radius: 1rem; border: 1px solid #b5d6ca; }
  h1 { margin: 0 0 1.4rem; font-size: 1.65rem; }
  form { display: grid; gap: .65rem; }
  input, select, button { font: inherit; padding: .65rem; width: 100%;
                         border: 1px solid #678c80; border-radius: .4rem; }
  button { background: #17614d; color: white; margin-top: .5rem; cursor: pointer; }
  [role="alert"] { color: #a12929; }
</style>
<main>
  <h1>Conversor de temperatura</h1>
  <form method="post">
    <label for="temperatura">Temperatura</label>
    <input id="temperatura" name="temperatura" type="number" step="any"
           value="{{ entrada }}" required>
    <label for="direccion">Conversión</label>
    <select id="direccion" name="direccion">
      <option value="c-f"{% if direccion == 'c-f' %} selected{% endif %}>
        Celsius a Fahrenheit
      </option>
      <option value="f-c"{% if direccion == 'f-c' %} selected{% endif %}>
        Fahrenheit a Celsius
      </option>
    </select>
    <button type="submit">Convertir</button>
  </form>
  {% if resultado is not none %}<p role="status">Resultado: <strong>{{ resultado }}</strong></p>{% endif %}
  {% if error %}<p role="alert">{{ error }}</p>{% endif %}
</main>
</html>
"""


def convertir(temperatura, direccion):
    if not isfinite(temperatura):
        raise ValueError("Ingresa una temperatura finita.")

    if direccion == "c-f":
        valor, unidad = temperatura * 1.8 + 32, "°F"
    elif direccion == "f-c":
        valor, unidad = (temperatura - 32) / 1.8, "°C"
    else:
        raise ValueError("Selecciona una conversión válida.")

    if not isfinite(valor):
        raise ValueError("El resultado está fuera del rango permitido.")
    return valor, unidad


@app.route("/", methods=["GET", "POST"])
def inicio():
    entrada = request.form.get("temperatura", "")
    direccion = request.form.get("direccion", "c-f")
    resultado = error = None

    if request.method == "POST":
        try:
            temperatura = float(entrada)
        except ValueError:
            error = "Ingresa una temperatura numérica."
        else:
            try:
                valor, unidad = convertir(temperatura, direccion)
                resultado = f"{valor:.12g} {unidad}"
            except ValueError as exc:
                error = str(exc)

    return render_template_string(
        PAGINA, entrada=entrada, direccion=direccion, resultado=resultado, error=error
    ), 400 if error else 200


if __name__ == "__main__":
    app.run(port=8000)
