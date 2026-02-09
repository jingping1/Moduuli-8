import mysql.connector

yhteys = mysql.connector.connect(
    host='127.0.0.1',
    port=3306,
    database='flight_game',
    user='root',  # 你 HeidiSQL 里登录的用户
    password='1314',  # 如果你 HeidiSQL 登录没填密码，这里就留空
    autocommit=True
)

if yhteys.is_connected():
    print("✅ 大功告成！Python 成功连上了你的 flight_game 数据库。")

    # 我们试着从你那个 airport 表里拿一条数据看看
    cursor = yhteys.cursor()
    icon_input = input("大哥，请输入你想查询的国家代码 (比如 FI): ").upper().strip()

    sql=f"SELECT name, type FROM airport WHERE iso_country = '{icon_input}'"
    cursor.execute(sql)
    tulokset = cursor.fetchall()

    if tulokset:
        for rivi in tulokset:
            print(f"机场:{rivi[0]},类型{rivi[1]}")
    else:
        print(f"❌ 抱歉大哥，数据库里没找到")


kursori = yhteys.cursor()
print("游标创建成功，准备好执行指令了！")

if not yhteys.is_connected():
    print("糟了大哥，断网了，正在尝试重新连接...")
    # 这里可以重新写一遍 connect 的代码
else:
    kursori = yhteys.cursor()

yhteys.close()