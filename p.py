
# เลือกคำนวนพื้นที่
def tatc() :
  print("1 : สามเหลี่ยม")
  print("2 : สี่เหลี่ยมผืนผ้า")
  c = input("คำนวน : ")

  try:
    c = int(c)
    if c == 1:
      tat()
    elif c == 2 :
      tat2()


  except:
    print("ข้อมูลไม่ถูกต้อง")
    tatc()

# คำนวนพื้นที่สามเหลี่ยม
def tat() :
  w = input("ฐาน : ")
  h = input("สูง : ")
  try:
    w = float(w)
    h = float(h)
    if w > 0 and h > 0:
      a = w * h / 2
      print ("พื้นที่สามเหลี่ยม : " + str(a))
      tatc()
  except:
    print("ข้อมูลไม่ถูกต้อง")
    tatc()

# คำนวนพื้นที่สี่เหลี่ยมผืนผ้า
def tat2() :
  w = input("ยาว : ")
  h = input("กว้าง : ")
  try:
    w = float(w)
    h = float(h)
    if w > 0 and h > 0:
      a = w * h
      print ("พื้นที่สี่เหลี่ยมผืนผ้า : " + str(a))
      tatc()
  except:
    print("ข้อมูลไม่ถูกต้อง")
    tat2()
  

tatc()



