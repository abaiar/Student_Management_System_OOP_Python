"""
 该类用于表示学生信息
 该类包含学生的姓名、年龄、学号、性别、手机号、邮箱、班级等属性。

"""
class Student:
    def __init__(self,name,age,id,gender,phone,desc):
        self.name = name
        self.age = age
        self.id = id
        self.gender = gender
        self.phone = phone
        self.desc = desc

    def __str__(self):
        return f"姓名：{self.name}，年龄：{self.age}，学号：{self.id}，性别：{self.gender}，手机号：{self.phone}，描述：{self.desc}"


if __name__ == '__main__':
    s1 = Student('张三',18,'2020001','男','13800000000','牛逼克拉斯')
    print(s1)
        