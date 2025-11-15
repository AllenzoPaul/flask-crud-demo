# Flask CRUD Demo

A simple Flask REST API demonstrating CRUD operations with in-memory storage and comprehensive logging.

## 1. Project Structure

```
flask-crud-demo/
│── app.py
│── requirements.txt
│── .gitignore
└── README.md
```

## 2. Features

- Simple Flask server
- CRUD operations on `/items`
- In-memory dictionary as database
- Auto-incrementing IDs
- Rotating file logging (`app.log`)
- Clean JSON responses
- Testable via Postman or curl

## 3. Cloning the Project (Lab Computer)

### Open terminal

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the Flask server

```bash
python app.py
```

API will run at: `http://localhost:5000`

## 4. API Endpoints

### Base Endpoints

#### GET `/`
Returns a welcome JSON message.

#### GET `/health`
Returns:
```json
{ "status": "ok" }
```

### Create Item

**POST** `/items`

Body (JSON):
```json
{
  "name": "Pen",
  "description": "Blue ink"
}
```

### List All Items

**GET** `/items`

### Get Single Item

**GET** `/items/<id>`

Example:
```
GET /items/1
```

### Update Item

**PUT** `/items/<id>`

Body example:
```json
{
  "name": "Updated Pen",
  "description": "New description"
}
```

### Delete Item

**DELETE** `/items/<id>`

## 5. Testing With Postman

### 1. Create item (POST)

- **URL:** `http://localhost:5000/items`
- **Body** → raw → JSON:
  ```json
  {
    "name": "Test Item",
    "description": "Created from Postman"
  }
  ```
- **Header:**
  ```
  Content-Type: application/json
  ```

### 2. Get all items

**GET** `http://localhost:5000/items`

### 3. Get item

**GET** `http://localhost:5000/items/1`

### 4. Update item

**PUT** `http://localhost:5000/items/1`

Body:
```json
{
  "name": "Updated"
}
```

### 5. Delete item

**DELETE** `http://localhost:5000/items/1`

## 6. Testing Using curl (Optional)

### Create
```bash
curl -X POST http://127.0.0.1:5000/items \
-H "Content-Type: application/json" \
-d '{"name":"Item1","description":"Demo item"}'
```

### List
```bash
curl http://127.0.0.1:5000/items
```

### Update
```bash
curl -X PUT http://127.0.0.1:5000/items/1 \
-H "Content-Type: application/json" \
-d '{"name":"Updated"}'
```

### Delete
```bash
curl -X DELETE http://127.0.0.1:5000/items/1
```

## 7. Logging

Logs are saved to: `app.log`

### Logging includes:

- Timestamp
- HTTP method & URL
- Request body
- Client IP
- CRUD operation details

`RotatingFileHandler` automatically manages log size and backups.

## 8. Running the App Again

Each new terminal session:

```bash
source venv/bin/activate
python app.py
```