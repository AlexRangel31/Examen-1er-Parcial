from abc import ABC, abstractmethod


class Empleado_a15(ABC):
    def __init__(self, rfc, apellidos, nombres):
        self._rfc = rfc
        self._apellidos = apellidos
        self._nombres = nombres

    def get_info(self):
        return f"RFC: {self._rfc}, Apellidos: {self._apellidos}, Nombres: {self._nombres}"

    @abstractmethod
    def calcular_sueldo_neto(self):
        pass


class EmpleadoVendedor_a15(Empleado_a15):
    def __init__(self, rfc, apellidos, nombres, monto_vendido, tasa_comision):
        super().__init__(rfc, apellidos, nombres)
        self._monto_vendido = monto_vendido
        self._tasa_comision = tasa_comision

        if self.calcular_ingresos() < 150:
            raise ValueError("El salario es menor al mínimo permitido (150 pesos)")

    def calcular_ingresos(self):
        return self._monto_vendido * self._tasa_comision

    def calcular_bonificacion(self):
        if self._monto_vendido < 1000:
            return 0
        elif self._monto_vendido <= 5000:
            return self.calcular_ingresos() * 0.05
        else:
            return self.calcular_ingresos() * 0.10

    def calcular_descuento(self):
        ingresos = self.calcular_ingresos()
        if ingresos < 1000:
            return ingresos * 0.11
        else:
            return ingresos * 0.15

    def calcular_sueldo_neto(self):
        ingresos = self.calcular_ingresos()
        bonificacion = self.calcular_bonificacion()
        descuento = self.calcular_descuento()
        return ingresos + bonificacion - descuento

class EmpleadoPermanente_a15(Empleado_a15):
    def __init__(self, rfc, apellidos, nombres, sueldo_base, num_seguro_social):
        super().__init__(rfc, apellidos, nombres)
        self._sueldo_base = sueldo_base
        self._num_seguro_social = num_seguro_social

        if self._sueldo_base < 150:
            raise ValueError("El salario base es menor a 150 pesos")

    def calcular_ingresos(self):
        return self._sueldo_base

    def calcular_descuento(self):
        return self._sueldo_base * 0.11

    def calcular_sueldo_neto(self):
        return self.calcular_ingresos() - self.calcular_descuento()


def mostrar_plantilla(empleados):
    print("Plantilla de Empleados")
    for nom_empleado in empleados:
        print(nom_empleado.get_info())
        print(f"Sueldo Neto: ${nom_empleado.calcular_sueldo_neto():.2f}")

if __name__ == "__main__":
    empleados = []

    try:
        empleados.append(EmpleadoVendedor_a15("RFC01", "Martínez", "Laura", 4000, 0.10))
        empleados.append(EmpleadoVendedor_a15("RFC02", "Díaz", "Carlos", 6000, 0.08))
        empleados.append(EmpleadoPermanente_a15("RFC03", "Fernández", "Luis", 5000, "SS123"))
        empleados.append(EmpleadoVendedor_a15("RFC13", "Rangel", "Alejandro", 7000, 0.07))
        empleados.append(EmpleadoPermanente_a15("RFC14", "Morales", "Ariel", 3000, "SS456"))
        empleados.append(EmpleadoPermanente_a15("RFC04", "Sánchez", "Ana", 3000, "SS456"))
    except ValueError as e:
        print("Error al crear empleado:", e)

    mostrar_plantilla(empleados)
