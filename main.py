from fastapi import FastAPI, HTTPException
import uvicorn


app = FastAPI()


users = [
    {'id': 1, 'name': 'Ali', 'address': 'Namangan'},
    {'id': 2, 'name': 'Vali', 'address': 'Fargona'},
    {'id': 3, 'name': 'Toxir', 'address': 'Andijon'},
    {'id': 4, 'name': 'Sobir', 'address': 'Toshkent'},
    {'id': 5, 'name': 'Jalil', 'address': 'Samarqand'}
]


@app.get('/')
def get_users() -> list[dict]:
    return users

@app.get('/users/{user_id}/')
def get_user(user_id: int):
    for user in users:
        if user.get('id') == user_id:
            return user
        raise HTTPException(status_code=404, detail='User not found!!!')

@app.get('/users/address/{user_address}/')
def get_user_address(user_address: str):
    for user in users:
        if user.get('address') == user_address:
            return user
    raise HTTPException(status_code=404, detail='User address not found!!!')



if __name__ == '__main__':
    uvicorn.run(app, port=8001)
