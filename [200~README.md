# AWS RDS + EC2 Project

## 📌 Overview
This project demonstrates how to:
- Create AWS RDS MySQL database
- Launch EC2 instance
- Connect EC2 to RDS
- Create table and insert data
- Access database using Python

## 🏗️ Architecture
User → EC2 → RDS

## ⚙️ Technologies Used
- AWS EC2
- AWS RDS (MySQL)
- Python
- MySQL

## 🚀 Steps

### 1. Create RDS
- Engine: MySQL
- Public access: Yes

### 2. Create EC2
- Amazon Linux
- Allow SSH

### 3. Configure Security Groups
- Allow port 3306 from EC2 to RDS

### 4. Connect EC2 to RDS
