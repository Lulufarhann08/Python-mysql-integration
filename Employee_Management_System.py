from mysql import connector


class EmployeeManagement:
    def __init__(self):
        self.connection = connector.connect(
            user = "root",
            password = "Abdulsalam@098",
            database = "employee_db",
            host = "localhost"
        )
        print("Database connected successfully")

    def get_object(self, employee_id=None):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from employees where employee_id = %s"
            values = (employee_id,)
            self.cursor.execute(query, values)
            record = self.cursor.fetchone()
            print(record)
        except Exception as e:
            print(e)
    def post(self, **kwargs):
        try:
            self.cursor = self.connection.cursor()
            query = """insert into employees(name,age,department,salary)
                       values(%s,%s,%s,%s)"""
            values = [v for v in kwargs.values()]
            self.cursor.execute(query,values)
            self.connection.commit()
            print("Data inserted successfully...!")
        except Exception as e:
            print(e)

    def get(self):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from employees"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)

    def retrieve(self, employee_id=None):
        try:
            record = self.get_object(employee_id=employee_id)
            if record != None:
                print(record)
            else:
                 print("No record found")
        except Exception as e:
            print(e)

    def put(self, employee_id=None, **kwargs):
        try:
            record = self.get_object(employee_id=employee_id)
            if record != None:
               self.cursor = self.connection.cursor()
               placeholder = ""
               for k in kwargs.keys():
                   placeholder += k + "=%s, "
               placeholder = placeholder.rstrip(", ")
               query = f"update employees set {placeholder} where employee_id=%s"
               values = [v for v in kwargs.values()]
               values.append(employee_id)
               self.cursor.execute(query,values)
               self.connection.commit()
               print("Employee updated successfully...!")
               print(record)
            else:
                print("No record found")
        except Exception as e:
            print(e)

    def delete(self, employee_id=None):
        try:
            record = self.get_object(employee_id=employee_id)
            if record != None:
                query = "delete from employees where employee_id=%s"
                self.cursor.execute(query,(employee_id, ))
                self.connection.commit()
                print("Employee deleted successfully...")
            else:
                print("No record found")
        except Exception as e:
            print(e)

    def salary(self):
        try:
            self.cursor = self.connection.cursor()
            query = "select * from employees where salary > 50000"
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)

    def count(self):
        try:
            self.cursor = self.connection.cursor()
            query = """select department,count(*) as Total_number
                      from employees group by department"""
            self.cursor.execute(query)
            record = self.cursor.fetchall()
            for i in record:
                print(i)
        except Exception as e:
            print(e)

    def highest_salary(self):
        try:
            self.cursor = self.connection.cursor()
            query = """select distinct salary from employees 
                      order by salary desc
                      limit 1 offset 1"""
            self.cursor.execute(query)
            record = self.cursor.fetchone()
            print(record)
            print("Found second highest salary")
        except Exception as e:
            print(e)

employee_instance = EmployeeManagement()
while True:
    print("A. Insertion")
    print("B. Display all employee")
    print("C. Search for an employee")
    print("D. Update employee details")
    print("E. Delete employee details")
    print("F. Display employee salary greater than 50000")
    print("G. Count the number employees in each department")
    print("H. display second highest salary details")


    choice = input("Enter a choice : ").upper()
    if choice == "A":
        print(employee_instance.post(name = "Anjal", age = 23, department = "HR", salary = 100000))
    elif choice == "B":
        print(employee_instance.get())
    elif choice == "C":
        print(employee_instance.retrieve(employee_id=2))
    elif choice == "D":
        print(employee_instance.put(employee_id=2,name = "Ashwathi",age = 24,department = "Python Developer",salary = 30000 ))
    elif choice == "E":
        print(employee_instance.delete(employee_id=1))
    elif choice == "F":
        print(employee_instance.salary())
    elif choice == "G":
        print(employee_instance.count())
    elif choice == "H":
        print(employee_instance.highest_salary())
    else:
        employee_instance.exit()

employee_instance.connection.close()