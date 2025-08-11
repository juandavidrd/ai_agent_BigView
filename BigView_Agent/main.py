from fastapi import FastAPI, HTTPException
import requests
import os

app = FastAPI()

# Configuración de la API del Agente de AI Foundry
AI_FOUNDRY_API_URL = os.getenv("AI_FOUNDRY_URL", "https://bv-ind-candidates-fdy.services.ai.azure.com/api/projects/Juan-Diaz")
AI_FOUNDRY_API_KEY = os.getenv("AI_FOUNDRY_KEY", "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6IkpZaEFjVFBNWl9MWDZEQmxPV1E3SG4wTmVYRSIsImtpZCI6IkpZaEFjVFBNWl9MWDZEQmxPV1E3SG4wTmVYRSJ9.eyJhdWQiOiJodHRwczovL2FpLmF6dXJlLmNvbSIsImlzcyI6Imh0dHBzOi8vc3RzLndpbmRvd3MubmV0L2ZjMDNhYzc1LTQyYzYtNDQwYS1iZWNmLWQzNDMxNTZiM2I3NC8iLCJpYXQiOjE3NTQ3Nzc0NTgsIm5iZiI6MTc1NDc3NzQ1OCwiZXhwIjoxNzU0NzgyNTMwLCJhY3IiOiIxIiwiYWlvIjoiQVhRQWkvOFpBQUFBSjdHMGF1M01lY1NkRTNpYmQwa0R0NWtOUzhzT2tFTXJ4RUtmNUlKZnBrZ2NBZW53a0cvS0ozOE5YTEQyWElmdmtoaVZVemN5dkJ5WGZQeksvc0txOEsxZEh0KzdYRjgxM3lHNzMzVW9jVVFmY0RIQmFFWkl2TmlqT2tONDg0VUY4a3lscGhTaEMrTi9LVWk2Q0FlNlFRPT0iLCJhbXIiOlsicHdkIiwibWZhIl0sImFwcGlkIjoiMDRiMDc3OTUtOGRkYi00NjFhLWJiZWUtMDJmOWUxYmY3YjQ2IiwiYXBwaWRhY3IiOiIwIiwiZ3JvdXBzIjpbIjBmYzlmNDU5LTUzN2YtNDU3Yy1iOWVjLWY2ZDQzOGQ3NjEzZCIsImUzYmRlYzdiLTM0ZjMtNDExYS05Y2E4LWE5ZjIzMDRiNjZjYSJdLCJpZHR5cCI6InVzZXIiLCJpcGFkZHIiOiIxOTAuMjYuMTMxLjc2IiwibmFtZSI6IkNhbmRpYXRlcyAwMDEiLCJvaWQiOiI1ZjAyODRhYi0zN2ZkLTQ2ZTAtYjY4My05ZDkwYmYxMWIwZTgiLCJwdWlkIjoiMTAwMzIwMDRGMDQ2OUJDRiIsInJoIjoiMS5BU1lBZGF3RF9NWkNDa1MtejlOREZXczdkRjl2cGhqZjJ4ZE1uZGNXTkhFcW5MNVNBUkltQUEuIiwic2NwIjoidXNlcl9pbXBlcnNvbmF0aW9uIiwic2lkIjoiMDA3YWRkMzktNDZhZC0zNGE4LTMyNzAtZTI0NWVmMWVlMjlkIiwic3ViIjoiZ0VQVk5TSHFhSmk0N2VWNnBXRmJmUUo4bGcxTldNWURJSERwTDlmeFAxNCIsInRpZCI6ImZjMDNhYzc1LTQyYzYtNDQwYS1iZWNmLWQzNDMxNTZiM2I3NCIsInVuaXF1ZV9uYW1lIjoiY2FuZGlkYXRlcy0wMDFAYmlndmlldy5jb20uY28iLCJ1cG4iOiJjYW5kaWRhdGVzLTAwMUBiaWd2aWV3LmNvbS5jbyIsInV0aSI6IllRRXlsM2xEV0VPejZMTUI2eFJuQUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfZnRkIjoibVdTamlSV0YzQ3dZTldDSVU0YXRQalNXel9jVVdoeUg4T2lnQWlGTGQ0NEJkWE4zWlhOME15MWtjMjF6IiwieG1zX2lkcmVsIjoiMiAxIn0.MacQlDpdImZ-Lv8MoRaT87abf20JX5r7sD_LYon7bXUei6Uz1de1jppmIz_H93FZAR8EdG5CEBndbAbaRknt_6Hamv3tfzjnF_-WekNmXdnHaahLttAFPdUGm6ReW12IgenBrNgjqT2Ad9xlGkYpIdHwPevUQLjnWhyw-c16lcGo8tI6nJZKjLQNqzeKAcCG_4j32Vs6eSGVrXbzzeRvI6e2Yqn-wOOJdlnwF-cGxBmA37vZEvj5FuB6hI3kAlJJMByiHCqaykKp0U3JbAEyqLwGJKgZt4D_lJrvgiHP1RirlkP6GLlIoxjPX_UXSmxSCR34sDbEZ0hlZZ63SLFP4w")
AI_FOUNDRY_API_VERSION = os.getenv("AI_FOUNDRY_VERSION", "2025-05-15-preview")
AI_FOUNDRY_API_AGENT_ID = os.getenv("AI_FOUNDRY_AGENT_ID", "asst_JirJvqTTiXJqcChs471lP1nS")
thread_id = "thread_lcYEjB6s5AUSOCxgZVwnGlXk"

# Mensaje de bienvenida
@app.get("/")
def read_root():
    return {"message": "Hola, bienvenido al FAQ del Ministerio de Salud!"}

# Endpoint para obtener información del agente
@app.get("/info")
def read_info():

    headers = {
        "Authorization": f"Bearer {AI_FOUNDRY_API_KEY}"
    }
    
    response = requests.get(f"{AI_FOUNDRY_API_URL}/assistants/{AI_FOUNDRY_API_AGENT_ID}?api-version={AI_FOUNDRY_API_VERSION}", headers=headers)

    # if response.status_code != 200:
    #     raise HTTPException(status_code=500, detail="Error llamando al agente")

    return response.json()

# Endpoint para crear un nuevo thread
@app.post("/create_thread")
def create_thread():

    headers = {
        "Authorization": f"Bearer {AI_FOUNDRY_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(f"{AI_FOUNDRY_API_URL}/threads?api-version={AI_FOUNDRY_API_VERSION}", headers=headers)
    thread_id = response.json()['id']

    # if response.status_code != 200:
    #     raise HTTPException(status_code=500, detail="Error llamando al agente")

    return thread_id

# Endpoint para agregar una pregunta al thread
@app.post("/add_question")
def add_question(question: str):
    headers = {
        "Authorization": f"Bearer {AI_FOUNDRY_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "role": "user",
        "content": question
    }

    response = requests.post(f"{AI_FOUNDRY_API_URL}/threads/{thread_id}/messages?api-version={AI_FOUNDRY_API_VERSION}", headers=headers, json=payload)

    # if response.status_code != 200:
    #     raise HTTPException(status_code=500, detail="Error llamando al agente")

    return response.json()

# Endpoint para ejecutar el thread
@app.post("/run_thread")
def run_thread():
    headers = {
        "Authorization": f"Bearer {AI_FOUNDRY_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "assistant_id": AI_FOUNDRY_API_AGENT_ID
    }

    response = requests.post(f"{AI_FOUNDRY_API_URL}/threads/{thread_id}/runs?api-version={AI_FOUNDRY_API_VERSION}", headers=headers, json=payload)

    # if response.status_code != 200:
    #     raise HTTPException(status_code=500, detail="Error llamando al agente")

    return response.json()

# Endpoint para visualizar la respuesta del agente
@app.get("/get_response")
def get_response():
    headers = {
        "Authorization": f"Bearer {AI_FOUNDRY_API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.get(f"{AI_FOUNDRY_API_URL}/threads/{thread_id}/messages?api-version={AI_FOUNDRY_API_VERSION}", headers=headers)
    text = response.json()['data'][0]['content'][0]['text']['value']

    # if response.status_code != 200:
    #     raise HTTPException(status_code=500, detail="Error llamando al agente")

    return text