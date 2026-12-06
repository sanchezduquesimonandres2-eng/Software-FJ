import random
import string


# Excepciones personalizadas
class LongitudInvalidaError(Exception):
    pass


class DatoNoNumericoError(Exception):
    pass


class ContrasenaInvalidaError(Exception):
    pass


# Clase Contraseña
class Contraseña:

    MAYUSCULAS = string.ascii_uppercase
    MINUSCULAS = string.ascii_lowercase
    NUMEROS = string.digits
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!."

    TODOS = MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES

    @classmethod
    def generar(cls, longitud):

        if not isinstance(longitud, int):
            raise DatoNoNumericoError(
                "La longitud debe ser un número."
            )

        if longitud < 8:
            raise LongitudInvalidaError(
                "La contraseña debe tener mínimo 8 caracteres."
            )

        caracteres_disponibles = list(dict.fromkeys(cls.TODOS))

        if longitud > len(caracteres_disponibles):
            raise LongitudInvalidaError(
                "La longitud supera los caracteres disponibles."
            )

        caracteres = [
            random.choice(cls.MAYUSCULAS),
            random.choice(cls.MINUSCULAS),
            random.choice(cls.NUMEROS),
            random.choice(cls.ESPECIALES)
        ]

        restantes = [
            c for c in caracteres_disponibles
            if c not in caracteres
        ]

        caracteres.extend(
            random.sample(restantes, longitud - 4)
        )

        random.shuffle(caracteres)

        return "".join(caracteres)

    @classmethod
    def validar(cls, contrasena):

        if not isinstance(contrasena, str):
            raise ContrasenaInvalidaError(
                "La contraseña debe ser texto."
            )

        if len(contrasena) < 8:
            raise ContrasenaInvalidaError(
                "Tiene menos de 8 caracteres."
            )

        if len(set(contrasena)) != len(contrasena):
            raise ContrasenaInvalidaError(
                "Tiene caracteres repetidos."
            )

        if not any(c in cls.MAYUSCULAS for c in contrasena):
            raise ContrasenaInvalidaError(
                "Falta una letra mayúscula."
            )

        if not any(c in cls.MINUSCULAS for c in contrasena):
            raise ContrasenaInvalidaError(
                "Falta una letra minúscula."
            )

        if not any(c in cls.NUMEROS for c in contrasena):
            raise ContrasenaInvalidaError(
                "Falta un número."
            )

        if not any(c in cls.ESPECIALES for c in contrasena):
            raise ContrasenaInvalidaError(
                "Falta un carácter especial."
            )

        if any(c not in cls.TODOS for c in contrasena):
            raise ContrasenaInvalidaError(
                "Contiene caracteres no permitidos."
            )

        return True

    # Clase que representa los cofres
class Cofre:

    TIPOS = {
        "Común": 10,
        "Raro": 25,
        "Legendario": 50,
        "Maldito": -20
    }

    def __init__(self, tipo):
        self.tipo = tipo
        self.puntos = self.TIPOS[tipo]

    @classmethod
    def obtener_aleatorio(cls):
        tipo = random.choice(
            ["Común", "Raro", "Legendario"]
        )
        return cls(tipo)

    def abrir(self):
        print(f"\n¡Has abierto un cofre {self.tipo}!")
        print(f"Puntos obtenidos: {self.puntos:+d}")
        return self.puntos

    # Clase principal que controla el juego
class JuegoCazador:

    def __init__(self):
        self.puntaje = 0
        self.rondas = 0

    def jugar_ronda(self):

        print("\n--- NUEVA RONDA ---")

        try:
            entrada = input(
                "¿Cuántos caracteres tendrá la contraseña? "
            )

            try:
                longitud = int(entrada)
            except ValueError:
                raise DatoNoNumericoError(
                    "Debes ingresar un número entero."
                )

            contrasena = Contraseña.generar(longitud)

            print(f"\nContraseña generada: {contrasena}")

            try:
                Contraseña.validar(contrasena)
                cofre = Cofre.obtener_aleatorio()

            except ContrasenaInvalidaError as error:
                print(f"Contraseña inválida: {error}")
                cofre = Cofre("Maldito")

            self.puntaje += cofre.abrir()
            self.rondas += 1

            print(f"Puntaje acumulado: {self.puntaje}")

        except (LongitudInvalidaError,
                DatoNoNumericoError) as error:
            print(f"\nError: {error}")
            print("Intenta nuevamente.")

        finally:
            print("\nFin de la ronda.")

    def iniciar(self):

        print("=" * 45)
        print("       JUEGO CAZADOR DE CONTRASEÑAS")
        print("=" * 45)

        continuar = "s"

        while continuar.lower() == "s":

            self.jugar_ronda()

            continuar = input(
                "\n¿Deseas jugar otra ronda? (s/n): "
            ).strip()

        print("\n========== RESULTADOS ==========")
        print(f"Rondas jugadas: {self.rondas}")
        print(f"Puntaje final: {self.puntaje}")
        print("¡Gracias por jugar!")
        print("================================")
        # Ejecución principal del programa
if __name__ == "__main__":
    juego = JuegoCazador()
    juego.iniciar()
    