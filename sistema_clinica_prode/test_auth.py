import requests
import json

# Test 1: Login and get token
print("=" * 60)
print("TEST 1: Login Endpoint")
print("=" * 60)

login_data = {
    "username": "admin",
    "password": "admin123"
}

try:
    response = requests.post(
        "http://localhost:8000/auth/login",
        data=login_data
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        token = response.json()["access_token"]
        print(f"\n✅ Token received successfully")
        print(f"Token: {token[:50]}...")
        
        # Test 2: Use token to access protected endpoint
        print("\n" + "=" * 60)
        print("TEST 2: Access Protected Endpoint (/pacientes/)")
        print("=" * 60)
        
        headers = {
            "Authorization": f"Bearer {token}"
        }
        
        response2 = requests.get(
            "http://localhost:8000/pacientes/",
            headers=headers
        )
        print(f"Status Code: {response2.status_code}")
        print(f"Response: {response2.text[:500]}")
        
        if response2.status_code == 200:
            print("\n✅ Authentication WORKING!")
        else:
            print("\n❌ Authentication FAILED!")
            print("Detailed error:", response2.json())
            
    else:
        print(f"\n❌ Login failed!")
        
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
