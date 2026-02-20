class CuentaBancaria:
    def _int_(self,titular,numero_cuenta, saldo= 0):
        self.titular =titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo
        
    def mostrar_info(self):
        print("Titular:", self.titular)
        print("Numero de cuenta :", self.numero_cuenta)
        print("Saldo actual es:", self.saldo)
        
    def depositar(self, monto):
        if monto > 0 :
            self.saldo += monto
            print("Deposito exitoso")
        else:
            print("El monto no debe sel mayor que 0")
    def retirar(self, monto):
        if monto > 0:
            if self.saldo >= monto:
                self.saldo -= monto
                print ("Su retiro fue exitoso.")
            else:
                print("fondos insuficientes")
        else:
            print("el monto debe ser mayor que 0")
        
# Lista de cuentas
cuentas = []


# FUNCIONES
def crear_cuenta():
    titular = input("Ingrese nombre del titular: ")
    numero = input("Ingrese número de cuenta: ")
    
    try:
        saldo = float(input("Ingrese saldo inicial: "))
    except ValueError:
        print("Saldo inválido. Se asignará saldo 0.")
        saldo = 0

    nueva_cuenta = CuentaBancaria(titular, numero, saldo)
    cuentas.append(nueva_cuenta)
    print("Cuenta creada correctamente.")


def mostrar_cuentas():
    if len(cuentas) == 0:
        print("No hay cuentas registradas.")
    else:
        for cuenta in cuentas:
            cuenta.mostrar_info()


def buscar_cuenta(numero):
    for cuenta in cuentas:
        if cuenta.numero_cuenta == numero:
            return cuenta
    return None


def realizar_deposito():
    numero = input("Ingrese número de cuenta: ")
    cuenta = buscar_cuenta(numero)

    if cuenta:
        try:
            monto = float(input("Ingrese monto a depositar: "))
            cuenta.depositar(monto)
        except ValueError:
            print("Monto inválido.")
    else:
        print("La cuenta no existe.")


def realizar_retiro():
    numero = input("Ingrese número de cuenta: ")
    cuenta = buscar_cuenta(numero)

    if cuenta:
        try:
            monto = float(input("Ingrese monto a retirar: "))
            if monto > cuenta.saldo:
                print("No se puede retirar más del saldo disponible.")
            else:
                cuenta.retirar(monto)
        except ValueError:
            print("Monto inválido.")
    else:
        print("La cuenta no existe.")


# MENÚ INTERACTIVO
while True:
    print("\n===== MENÚ =====")
    print("1. Crear cuenta")
    print("2. Mostrar cuentas")
    print("3. Depositar dinero")
    print("4. Retirar dinero")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        crear_cuenta()
    elif opcion == "2":
        mostrar_cuentas()
    elif opcion == "3":
        realizar_deposito()
    elif opcion == "4":
        realizar_retiro()
    elif opcion == "5":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida. Intente nuevamente.")