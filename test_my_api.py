import requests

def test_get_non_existent_user():
  
    url = "https://jsonplaceholder.typicode.com/users/99999"
    response = requests.get(url)
    

    assert response.status_code == 404
    print("\n查询不存在的用户返回了 404")


def test_create_new_user():
    url = "https://jsonplaceholder.typicode.com/users"
    payload = {
        "name": "软件测试实习生",
        "username": "Tester_Yu",
        "email": "tester@example.com"
    }
    response = requests.post(url, json=payload)
    
   
    assert response.status_code == 201
    
    assert response.json()["name"] == "软件测试实习生"
    print("\n成功创建用户并校验了返回数据")