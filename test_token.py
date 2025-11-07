"""
Script para probar la generación y validación de tokens JWT
"""
from app.core.security import create_access_token, decode_access_token
from app.core.config import settings

def test_token():
    print("🔍 Probando generación y validación de tokens JWT...")
    print()
    
    # Crear un token de prueba
    test_data = {"sub": 1}
    token = create_access_token(test_data)
    
    print(f"✅ Token generado: {token}")
    print()
    
    # Intentar decodificar el token
    try:
        payload = decode_access_token(token)
        
        if payload:
            print(f"✅ Token decodificado exitosamente:")
            print(f"   Payload: {payload}")
            print(f"   User ID: {payload.get('sub')}")
            print(f"   Expiration: {payload.get('exp')}")
        else:
            print("❌ Error: No se pudo decodificar el token")
    except Exception as e:
        print(f"❌ Error al decodificar: {e}")
        
        # Intentar decodificar manualmente para debug
        from jose import jwt
        try:
            payload_manual = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
            print(f"✅ Decodificación manual exitosa: {payload_manual}")
        except Exception as manual_error:
            print(f"❌ Error en decodificación manual: {manual_error}")
    
    print()
    print(f"🔧 Configuración:")
    print(f"   SECRET_KEY: {settings.SECRET_KEY[:10]}...")
    print(f"   ACCESS_TOKEN_EXPIRE_MINUTES: {settings.ACCESS_TOKEN_EXPIRE_MINUTES}")

if __name__ == "__main__":
    test_token()