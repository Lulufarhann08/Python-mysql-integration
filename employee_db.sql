create database employee_db;
use employee_db;
create table employees(employee_id int primary key auto_increment,
                        name varchar(100),
                        age int,
                        department varchar(50),
                        salary decimal(10,2));
