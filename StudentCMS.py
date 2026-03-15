"""
该类用于表示学生管理系统的操作
"""

from student import Student
import os
from dotenv import load_dotenv

load_dotenv()
manager_password = os.getenv('manager_password')

class StudentCMS():
    def __init__(self):
        self.stu_list = []

    def __str__(self):
        return f"学生管理系统，当前学生数量：{len(self.stu_list)}"
    
    def show_view(self):
        print("*"*30)
        print("学生管理系统")
        print('\t1.添加学生信息')
        print('\t2.删除学生信息')
        print('\t3.修改学生信息')
        print('\t4.查询单个学生信息')
        print('\t5.查询所有学生信息')
        print('\t6.保存学生信息')
        print('\t0.退出系统')
        print("*"*30)

    def add_stu(self):
        name = input('请输入学生姓名：')
        age = int(input('请输入学生年龄：'))
        id = input('请输入学生学号：')
        gender = input('请输入学生性别：')
        phone = input('请输入学生手机号：')
        desc = input('请输入学生描述：')
        stu = Student(name,age,id,gender,phone,desc)
        self.stu_list.append(stu)
        print('添加成功')
        print()

    def del_stu(self):
        name = input('请输入需要删除的学生姓名')
        id = input('请输入需要删除的学生学号')
        for stu in self.stu_list:
            if stu.id == id and stu.name == name:
                self.stu_list.remove(stu)
                print(f'删除成功,删除的学生姓名和学号为：{stu.name} {stu.id}')
                print()
                break
        else:
            print('该学生不存在')
            print()

    def update_stu(self):
        name = input('请输入需要修改的学生姓名')
        id = input('请输入需要修改的学生学号')
        for stu in self.stu_list:
            if stu.id == id and stu.name == name:
                print('当前学生信息：')
                print(stu)
                choice = input('是否确认修改？(Y/N)')
                if choice.lower() == 'y':
                    stu.name = input('请输入新的姓名：')
                    stu.age = int(input('请输入新的年龄：'))
                    stu.gender = input('请输入新的性别：')
                    stu.phone = input('请输入新的手机号：')
                    stu.desc = input('请输入新的描述：')
                    print('修改后的学生信息：')
                    print(stu)
                print('修改成功')
                print()
                break
        else:
            print('该学生不存在')
            print()
        

    def qury_stu(self):
        name = input('请输入需要查询的学生姓名')
        id = input('请输入需要查询的学生学号')
        for stu in self.stu_list:
            if stu.id == id and stu.name == name:
                print('查询到的学生信息：')
                print(stu)
                print()
                break
        else:
            print('该学生不存在')
            print()

    def save_stu(self):
        with open('./Student_Management_System_OOP_Python/stu.txt','w',encoding='utf-8') as f:
            stu_dict = [stu.__dict__ for stu in self.stu_list]
            f.write(str(stu_dict)) ##记得转成字符串 

    def showall_stu(self):
        manager = input('请输入管理员密码')
        if manager != manager_password:
            print('密码错误')
            return
        elif len(self.stu_list) == 0:
            print('当前没有学生信息')
            print()
            return
        else:
            for stu in self.stu_list:
                print(stu)
            print()

    def execute(self):
        try:
            self.load_stu()
        except FileNotFoundError:
            with open('./Student_Management_System_OOP_Python/stu.txt','w',encoding='utf-8') as f:
                f.write('[]')
        while True:
            self.show_view()
            choice = input("请输入您的选择：")
            if choice == '1':
                print("添加学生信息")
                self.add_stu()
            elif choice == '2':
                print("删除学生信息")
                self.del_stu()
            elif choice == '3':
                print("修改学生信息")
                self.update_stu()
            elif choice == '4':
                print("查询单个学生信息")
                self.qury_stu()
            elif choice == '5':
                print("查询所有学生信息")
                self.showall_stu()
            elif choice == '6':
                print("保存学生信息")
                self.save_stu()
                print('保存成功')
            elif choice == '0':
                result = input("是否确认退出系统？(Y/N)")
                if result.lower() == 'y': # 转换为小写字母后再比较，避免用户输入大写字母而导致的错误
                    self.save_stu()
                    print("系统已退出")
                    break
                else:
                    continue
            else:
                print("输入错误，请重新输入")
                continue

    def load_stu(self):
        with open('./Student_Management_System_OOP_Python/stu.txt','r',encoding='utf-8') as f:
            stu_data = f.read()
            stu_list =eval(stu_data)
            if len(stu_list) == 0:
                stu_list = []               
                return
            else:
                self.stu_list = [Student(**stu) for stu in stu_list]

if __name__ == '__main__':
    cms = StudentCMS()
    cms.execute()
