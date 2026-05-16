import asyncio
from google import genai
from google.genai import types
from mcp import ClientSession
from mcp.client.stdio import (stdio_client,StdioServerParameters)

# FUNCION PRINCIPAL
async def generate():

    client = genai.Client(api_key= "AIzaSyAW2HR45gaM7TR1iQLvHS6rpuwq9G2U22Q") # Reemplaza con tu API Key de Google Gemini

    server_params = StdioServerParameters(
    command=r"C:\Users\estudiante\Desktop\agente_mcp\venv\Scripts\python.exe",
    args=["mi_servidor_mcp.py"],    
    )

    # CONEXIÓN MCP
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:
            await session.initialize() # Inicializar MCP

            #instrucciones del sistema
            instrucciones_sistema=(
                "Eres un asistente técnico experto.Usa las herramientas MCP siempre que "
                "el usuario quiera trabajar con archivos o directorios."
            )

            #configuración del chat, se le indica que use las herramientas MCP
            configuracion=types.GenerateContentConfig(
                system_instruction=instrucciones_sistema,
                tools=[session], # MCP
                thinking_config=types.ThinkingConfig(
                    thinking_budget=1024 #ventana de razonamiento del modelo
                ),
                temperature=0.8,
            )

            #modelo a usar
            modelo="gemini-2.5-flash-lite" #cambiar por "gemini-2.5-flash" si se desea usar ese modelo
            chat = client.aio.chats.create(model=modelo,config=configuracion)

            print("================================")
            print("       CHAT MCP + GEMINI")
            print("================================")
            print("Escribe 'salir' para terminar")

            while True:

                pregunta = input("Tú: ")
                if pregunta.lower() in ["salir", "exit"]:
                    break
                print("\n Pensando...\n")

                try:
                    response = await chat.send_message(
                        pregunta
                    )

                    print(response.text)

                except Exception as e:

                    print("\n Error:")
                    print(str(e))


if __name__ == "__main__":
    asyncio.run(generate())     