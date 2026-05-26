from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(
    title="Student CRUD API",
    description="FastAPI Full CRUD Operation",
    version="1.0"
)

students = {}


class Student(BaseModel):
    name: str
    age: int


@app.get("/", response_class=HTMLResponse)
def home():

    return """

<!DOCTYPE html>
<html>

<head>

    <title>Student CRUD App</title>

    <style>

        *{
            margin:0;
            padding:0;
            box-sizing:border-box;
            font-family:Arial;
        }

        body{
            background:#eef2ff;
        }

        .container{
            width:90%;
            max-width:1100px;
            margin:40px auto;
        }

        .header{
            background:#4f46e5;
            color:white;
            padding:25px;
            border-radius:12px;
            text-align:center;
            margin-bottom:30px;
        }

        .card{
            background:white;
            padding:25px;
            border-radius:12px;
            box-shadow:0 0 15px rgba(0,0,0,0.1);
            margin-bottom:30px;
        }

        h2{
            margin-bottom:20px;
            color:#333;
        }

        input{
            width:100%;
            padding:12px;
            margin-bottom:15px;
            border:1px solid #ccc;
            border-radius:6px;
            font-size:16px;
        }

        button{
            border:none;
            padding:12px 18px;
            border-radius:6px;
            cursor:pointer;
            font-size:15px;
            color:white;
        }

        .add-btn{
            background:#4f46e5;
        }

        .update-btn{
            background:orange;
        }

        .delete-btn{
            background:red;
        }

        .refresh-btn{
            background:green;
            margin-bottom:15px;
        }

        button:hover{
            opacity:0.9;
        }

        table{
            width:100%;
            border-collapse:collapse;
            margin-top:20px;
        }

        table th{
            background:#4f46e5;
            color:white;
            padding:12px;
        }

        table td{
            padding:12px;
            text-align:center;
            border-bottom:1px solid #ddd;
        }

        .message{
            margin-top:15px;
            font-weight:bold;
            color:green;
        }

        @media(max-width:768px){

            table{
                font-size:13px;
            }

            button{
                margin-bottom:5px;
            }
        }

    </style>

</head>

<body>

    <div class="container">

        <div class="header">
            <h1>Student Management System</h1>
            <p>FastAPI Full CRUD Operation</p>
        </div>

        <div class="card">

            <h2>Add / Update Student</h2>

            <input type="number" id="studentId" placeholder="Enter Student ID">

            <input type="text" id="name" placeholder="Enter Student Name">

            <input type="number" id="age" placeholder="Enter Student Age">

            <button class="add-btn" onclick="addStudent()">
                Add Student
            </button>

            <button class="update-btn" onclick="updateStudent()">
                Update Student
            </button>

            <div class="message" id="message"></div>

        </div>

        <div class="card">

            <h2>Students List</h2>

            <button class="refresh-btn" onclick="loadStudents()">
                Refresh Students
            </button>

            <table>

                <thead>

                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Age</th>
                        <th>Actions</th>
                    </tr>

                </thead>

                <tbody id="studentTable">

                </tbody>

            </table>

        </div>

    </div>

<script>

    async function addStudent(){

        const id = document.getElementById("studentId").value;

        const name = document.getElementById("name").value;

        const age = document.getElementById("age").value;

        const response = await fetch(`/students?id=${id}`,{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                name:name,
                age:parseInt(age)
            })
        });

        const data = await response.json();

        document.getElementById("message").innerHTML = data.message;

        clearForm();

        loadStudents();
    }


    async function loadStudents(){

        const response = await fetch("/students");

        const data = await response.json();

        let rows = "";

        for(let id in data){

            rows += `

                <tr>

                    <td>${id}</td>

                    <td>${data[id].name}</td>

                    <td>${data[id].age}</td>

                    <td>

                        <button class="update-btn"
                        onclick="editStudent(${id},
                        '${data[id].name}',
                        ${data[id].age})">
                            Edit
                        </button>

                        <button class="delete-btn"
                        onclick="deleteStudent(${id})">
                            Delete
                        </button>

                    </td>

                </tr>

            `;
        }

        document.getElementById("studentTable").innerHTML = rows;
    }


    function editStudent(id, name, age){

        document.getElementById("studentId").value = id;

        document.getElementById("name").value = name;

        document.getElementById("age").value = age;
    }


    async function updateStudent(){

        const id = document.getElementById("studentId").value;

        const name = document.getElementById("name").value;

        const age = document.getElementById("age").value;

        const response = await fetch(`/students/${id}`,{

            method:"PUT",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                name:name,
                age:parseInt(age)
            })
        });

        const data = await response.json();

        document.getElementById("message").innerHTML = data.message;

        clearForm();

        loadStudents();
    }


    async function deleteStudent(id){

        await fetch(`/students/${id}`,{
            method:"DELETE"
        });

        loadStudents();
    }


    function clearForm(){

        document.getElementById("studentId").value = "";

        document.getElementById("name").value = "";

        document.getElementById("age").value = "";
    }


    loadStudents();

</script>

</body>
</html>

"""


@app.post("/students")
def create_student(id: int, student: Student):

    if id in students:
        raise HTTPException(
            status_code=400,
            detail="Student ID already exists"
        )

    students[id] = student

    return {
        "message": "Student Added Successfully",
        "data": student
    }


@app.get("/students")
def get_students():

    return students


@app.get("/students/{id}")
def get_student(id: int):

    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    return students[id]


@app.put("/students/{id}")
def update_student(id: int, student: Student):

    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    students[id] = student

    return {
        "message": "Student Updated Successfully"
    }


@app.delete("/students/{id}")
def delete_student(id: int):

    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    del students[id]

    return {
        "message": "Student Deleted Successfully"
    }