import math

angulo = float(input("digite um angulo: "))

rad = math.radians(angulo)
#sen/cos/tan
seno = math.sin(rad)
cos = math.cos(rad)
tan = math.tan(rad)

print("O valor do ângulo {} é sen {}, cos {} e tan {}".format(angulo,seno,cos,tan))
