import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import webbrowser
import mysql.connector

# ----------------- Configuración MySQL -----------------
def registrar_comando(comando):
    DB_CONFIG = {
        'host': 'localhost',
        'user': 'root',
        'password': '',
        'database': 'asistente_db'
    }

    try:
        conexion = mysql.connector.connect(**DB_CONFIG)
        cursor = conexion.cursor()
        hora_actual = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        query = "INSERT INTO registros (comando, hora) VALUES (%s, %s)"
        cursor.execute(query, (comando, hora_actual))
        conexion.commit()
        conexion.close()
        print("✅ Registro insertado correctamente en la base de datos")
    except mysql.connector.Error as err:
        print(f"⚠ Error en la base de datos: {err}")


# ----------------- Configuración de voz -----------------
name = 'lancelot'
listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def talk(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("🎤 Escuchando...")
            voice = listener.listen(source)
            rec = listener.recognize_google(voice)
            rec = rec.lower()
            if name in rec:
                rec = rec.replace(name, '').strip()
            print(f"Reconocido: {rec}")
            return rec
    except sr.WaitTimeoutError:
        print("No escuché nada.")
    except sr.UnknownValueError:
        print("No entendí lo que dijiste.")
    except Exception as e:
        print(f"Error inesperado: {e}")
    return None  # <- Retorna None si no se reconoce nada

def run():
    rec = listen()
    if not rec:
        return "No se recibió ningún comando."

    registrar_comando(rec)  

    # ----------------- Comandos -----------------
    if 'reproduce' in rec:
        music = rec.replace('reproduce', '').strip()
        respuesta = f"Reproduciendo {music}"
        talk(respuesta)
        pywhatkit.playonyt(music)

    elif 'hora' in rec:
        hora = datetime.datetime.now().strftime('%I:%M %p')
        respuesta = f"La hora es {hora}"
        talk(respuesta)

    elif 'como estas' in rec:
        respuesta = "¡Estoy bien, aquí contestando como una IA! ¿Y tú?"
        talk(respuesta)

    elif 'uno mas uno' in rec:
        respuesta = "No voy a contestar eso, ¿crees que soy una calculadora? Pero es 2."
        talk(respuesta)

    elif 'open' in rec:
        sitio = rec.replace('open', '').strip()
        respuesta = f"Abriendo {sitio}"
        talk(respuesta)
        webbrowser.open(f'https://www.{sitio}.com')

    elif 'educa' in rec:
        respuesta = "Abriendo Educa-T"
        talk(respuesta)
        webbrowser.open('https://www.educa-t.unach.mx/login/index.php')

    else:
        respuesta = f"No entendí el comando: {rec}"
        talk("No entendí lo que dijiste.")

    print(f"Resultado: {respuesta}")  # Muestra el resultado en la terminal

if __name__ == "__main__":
    input("Presiona Enter para empezar a escuchar...")
    resultado = run()
    print("Resultado:", resultado)
