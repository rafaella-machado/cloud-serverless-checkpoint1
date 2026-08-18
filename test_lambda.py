import json
from lambda_function import lambda_handler

def test_get_root_returns_200():
    result = lambda_handler({"httpMethod": "GET", "path": "/"}, {})
    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert body["message"] == "Checkpoint 1 - OK"
    assert body["status"] == "success"

def test_get_health_returns_200():
    result = lambda_handler({"httpMethod": "GET", "path": "/health"}, {})
    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert body["status"] == "ok"

def test_get_unknown_route_returns_404():
    result = lambda_handler({"httpMethod": "GET", "path": "/rota-inexistente"}, {})
    assert result["statusCode"] == 404

if __name__ == "__main__":
    test_get_root_returns_200()
    test_get_health_returns_200()
    test_get_unknown_route_returns_404()
    print("Todos os testes passaram.")
