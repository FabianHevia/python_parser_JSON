'''

Implementar un parser JSON desde cero en Python, 
sin usar json, ast.literal_eval ni nada similar.

La idea es leer un string JSON y convertirlo en 
estructuras Python: dict, list, int, float, bool, None, str.

Debemos ir leyendo carácter por carácter, moviendo un índice.

'''

# Comenzamos con el parseador de JSON y sus funciones

class JSONParser:
    def __init__(self, text):
        self.text = text
        self.i = 0

    def parse(self):
        value = self._parse_value()
        self._skip_whitespace()
        if self.i != len(self.text):
            raise ValueError("JSON inválido: caracteres extra al final")
        return value

    def _skip_whitespace(self):
        while self.i < len(self.text) and self.text[self.i].isspace():
            self.i += 1

    def _parse_value(self):
        self._skip_whitespace()
        char = self.text[self.i]

        if char == '"':
            return self._parse_string()
        if char.isdigit() or char == "-":
            return self._parse_number()
        if char == "{":
            return self._parse_object()
        if char == "[":
            return self._parse_array()

        # literales
        if self.text.startswith("true", self.i):
            self.i += 4
            return True
        if self.text.startswith("false", self.i):
            self.i += 5
            return False
        if self.text.startswith("null", self.i):
            self.i += 4
            return None

        raise ValueError("Valor JSON no reconocido")

    def _parse_string(self):
        self.i += 1  # saltamos comilla inicial
        start = self.i

        while self.i < len(self.text) and self.text[self.i] != '"':
            self.i += 1

        if self.i >= len(self.text):
            raise ValueError("String no cerrado")

        result = self.text[start:self.i]
        self.i += 1  # saltamos comilla final
        return result

    def _parse_number(self):
        start = self.i

        if self.text[self.i] == "-":
            self.i += 1

        while self.i < len(self.text) and (self.text[self.i].isdigit() or self.text[self.i] in ".eE"):
            self.i += 1

        num = self.text[start:self.i]

        return float(num) if "." in num or "e" in num or "E" in num else int(num)

    def _parse_array(self):
        self.i += 1  # [
        arr = []
        self._skip_whitespace()

        if self.text[self.i] == "]":
            self.i += 1
            return arr

        while True:
            arr.append(self._parse_value())
            self._skip_whitespace()

            if self.text[self.i] == "]":
                self.i += 1
                return arr

            if self.text[self.i] != ",":
                raise ValueError("Se esperaba coma en array")

            self.i += 1

    def _parse_object(self):
        self.i += 1  # {
        obj = {}
        self._skip_whitespace()

        if self.text[self.i] == "}":
            self.i += 1
            return obj

        while True:
            self._skip_whitespace()

            if self.text[self.i] != '"':
                raise ValueError("Las claves deben estar entre comillas en JSON")

            key = self._parse_string()
            self._skip_whitespace()

            # FIX IMPORTANTE: saltar espacios antes de validar ':'
            if self.text[self.i] != ":":
                raise ValueError("Se esperaba ':' en objeto")

            self.i += 1
            value = self._parse_value()
            obj[key] = value
            self._skip_whitespace()

            if self.text[self.i] == "}":
                self.i += 1
                return obj

            if self.text[self.i] != ",":
                raise ValueError("Se esperaba coma entre pares clave-valor")

            self.i += 1


# JSON de prueba (con mis datos por ejemplo)

json_text = '''
{
  "name": "Fabian",
  "age": 23,
  "skills": ["Python", "PHP", "JS"],
  "activo": true,
  "puntos": null
}
'''

parser = JSONParser(json_text)
resultado = parser.parse()

print(resultado)
