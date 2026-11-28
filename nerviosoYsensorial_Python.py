"""
Proyecto: Modelado y control del sistema nervioso y sensorial

Departamento de Ingeniería Eléctrica y Electrónica, Ingeniería Biomédica
Tecnológico Nacional de México [TecNM - Tijuana]
Blvd. Alberto Limón Padilla s/n, C.P. 22454, Tijuana, B.C., México

Nombre del alumno: Garcia Grijalva Armando
Número de control: 23212180
Correo institucional: l23212180@tectijuana.edu.mx

Asignatura: Modelado de Sistemas Fisiológicos
Docente: Dr. Paul Antonio Valle Trujillo; paul.valle@tectijuana.edu.mx

"""
import numpy as np
import math as m
import control as ctrl
import matplotlib.pyplot as plt

# Datos generales de la simulación
x0,t0,tend,dt,w,h = 0,0,10,1E-3,10,5
N = round(tend/dt) + 1
t = np.linspace(t0,tend,N)
t_ini, t_fin = 1, 2   # el pulso dura de 1 s a 2 s
u = np.where((t >= t_ini - dt/2) & (t < t_fin - dt/2), 1.0, 0.0)

def sis(R1, R2, R3, C1, C2, nombre):
    L = 1E-6
    a3 = L * R2 * R3 * C1 * C2
    a2 = R1 * R2 * R3 * C1 * C2 + L * ((R2 + R3) * C1 + R3 * C2)
    a1 = R1 * ((R2 + R3) * C1 + R3 * C2) + L + R2 * R3 * C2
    a0 = R1 + R2 + R3
    num = [R3]
    den = [a3, a2, a1, a0]
    sys = ctrl.tf(num, den)
    print(f"Función de transferencia {nombre}: {sys}\n")
    return sys

sysControl = sis(8E3, 6E3, 150E3, 2E-6, 1E-6, "Control")
sysCaso = sis(24E3, 30E3, 22E3, 68E-6, 10E-6,"Caso")

# Componentes del controlador
kP,kI,kD = 2933219.9748,258535648.17,7394.1764
Cr = 1E-6
Re = 1/(Cr*kI)
Rr = kP*Re
Ce = kD/Rr
numPID = [Re*Rr*Ce*Cr,Re*Ce+Rr*Cr,1]
denPID = [Re*Cr,0]
PID = ctrl.tf(numPID,denPID)
print(f"El valor de la capacitancia Ce es de {Ce} Faradios.\n")
print(f"El valor de la capacitancia Cr es de {Cr} Faradios.\n")
print(f"El valor de la resistencia Re es de {Re} Ohms.\n")
print(f"El valor de la resistencia Rr es de {Rr} Ohms.\n")
print(f"Función de transferencia del controlador PID: {PID}\n")

# Sistema de control en lazo cerrado
sysPID = ctrl.feedback(ctrl.series(PID,sysCaso),1,sign = -1)
print(f"Función de transferencia en lazo cerrado: {sysPID}\n")

#Colores
clr1 = np.array([97, 157, 198])/255;
clr2 = np.array([255, 154, 0])/255;
clr3 = np.array([113, 149, 30])/255;
clr4 = np.array([84, 33, 119])/255;

# Funciones del sistema en lazo abierto y lazo cerrado
def openloop(t,sys,u):
    _,Vs = ctrl.forced_response(sys,t,u,x0)
    return Vs

def closedloop(t,sys,u):
    _,tratamientoPID = ctrl.forced_response(sys,t,u,x0)
    return tratamientoPID

#Respuestas: Simulaciones numéricas
Control = openloop(t,sysControl,u)
Caso = openloop(t,sysCaso,u)
Tratamiento = closedloop(t,sysPID,Control)
fg = plt.figure()
fg.set_size_inches(w,h)
plt.rcParams['font.size'] = 11
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.plot(t,u,'-',linewidth=1.5,color=clr1,label='Ve(t)')
plt.plot(t,Control,'-',linewidth=1.5,color=clr2,label='Vs(t): Control')
plt.plot(t,Caso,'-',linewidth=1.5,color=clr3,label='Vs(t): Caso')
plt.plot(t,Tratamiento,'--',linewidth=1.5,color=clr4,label='PID(t)')
plt.xlim(0,10); plt.xticks(np.arange(0,11,1))
plt.ylim(-0.1,1.2); plt.yticks(np.arange(-0.1,1.3,0.1))
plt.xlabel('t [s]')
plt.ylabel('Ve(t) [V]')
plt.legend(bbox_to_anchor=(0.5,-0.25),loc='center',ncol=4,frameon=False)
plt.show()
fg.savefig('SeñalNervioso&Sensorial_Python.pdf',bbox_inches='tight')