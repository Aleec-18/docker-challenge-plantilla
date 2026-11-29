from app import app

def test_home_status_code():
    # Creamos un cliente de pruebas de Flask
    client = app.test_client()
    # Verificamos que la ruta principal responda (aunque no haya base de datos, Flask responde el HTML)
    response = client.get("/")
    assert response.status_code == 200
