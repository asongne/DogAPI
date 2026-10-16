# Dog API

A Django REST Framework API for managing dog breeds and dogs.

## Setup on Windows

From this folder, run:

```powershell
py -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py runserver
```

Using the virtual environment's Python directly avoids needing to enable
PowerShell script activation.

## Endpoints

Both endpoints with and without a trailing slash are accepted:

| Method | URL | Purpose |
|---|---|---|
| GET | `/api/dogs` | List dogs |
| POST | `/api/dogs` | Create a dog |
| GET | `/api/dogs/<id>` | Retrieve a dog |
| PUT | `/api/dogs/<id>` | Replace a dog |
| DELETE | `/api/dogs/<id>` | Delete a dog |
| GET | `/api/breeds` | List breeds |
| POST | `/api/breeds` | Create a breed |
| GET | `/api/breeds/<id>` | Retrieve a breed |
| PUT | `/api/breeds/<id>` | Replace a breed |
| DELETE | `/api/breeds/<id>` | Delete a breed |

Breed `size` must be `Tiny`, `Small`, `Medium`, or `Large`. The four breed
ratings must each be integers from 1 to 5. Create a breed first, then pass its
ID as the dog's `breed` value.

Run the tests with:

```powershell
venv\Scripts\python.exe manage.py test dogapi
```
