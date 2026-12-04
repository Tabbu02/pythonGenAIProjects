from DbConnection import get_db
# from StudentService import StudentService
class StudentService:
    def get_students(self):
         db=get_db()
         cursor=db.cursor()
         cursor.execute("select * from students")
         result=cursor.fetchall()
         cursor.close()
         return result

    def add_student(self,name,course,fee):
        db=get_db()
        cursor=db.cursor()
        cursor.execute("insert into students(Name,Course,Fee) values(%s,%s,%s)",(name,course,fee))
        db.commit()
        cursor.close()
        return "Data added successfully"
    def delete_student(self,id):
        db=get_db()
        cursor=db.cursor()
        cursor.execute("delete from students where Id=%s",(id))
        db.commit()
        cursor.close()
    def get_student(self,id):
        db=get_db()
        cursor=db.cursor()
        cursor.execute("select * from students where Id=%s",(id))
        result=cursor.fetchone()
        cursor.close()
        return result
    def update_student(self,id,name,course,fee):
        db=get_db()
        cursor=db.cursor()
        cursor.execute("insert into students where Id=%s",(id))
        db.commit()
        cursor.close()

