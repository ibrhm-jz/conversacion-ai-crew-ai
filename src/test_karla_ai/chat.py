#!/usr/bin/env python
"""Agente conversacional interactivo."""

from crewai import Agent


def run_chat():
    """Ejecuta un agente conversacional interactivo."""
    
    agent = Agent(
        role="Asistente IA Conversacional",
        goal="Ayudar al usuario respondiendo preguntas y manteniendo una conversación natural y útil",
        backstory="Eres un asistente IA amable, inteligente y servicial. Respondes honestamente, eres conciso cuando es necesario pero también puedes elaborar si se requiere. Siempre intentas ser útil.",
        llm="openrouter/openai/gpt-4.1",
        verbose=True,
        allow_delegation=False,
    )
    
    print("\n" + "="*60)
    print("🤖 Agente Conversacional - CrewAI")
    print("="*60)
    print("Escriba 'salir' o 'exit' para terminar la conversación\n")
    
    while True:
        try:
            user_input = input("Tú: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ["salir", "exit", "quit"]:
                print("\n👋 ¡Hasta luego!")
                break
            
            print("\n🔄 Pensando...\n")
            result = agent.kickoff(user_input)
            print(f"\nAgente: {result.raw}\n")
            print("-" * 60 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n👋 Conversación interrumpida. ¡Hasta luego!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    run_chat()
