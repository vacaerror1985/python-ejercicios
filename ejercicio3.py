#Condiciones
MONTO_COMPRA_DESC= 1000

monto_compra = float(input("Cual fue el monto de tu compra ? "))
es_miembro = input("Eres miembro de la Tienda (SI/NO): ")

#Validaciones
if monto_compra >= MONTO_COMPRA_DESC and es_miembro.strip().lower() == 'si':
    descuento = 0.1
    monto_descuento = monto_compra * descuento
    monto_final = monto_compra- monto_descuento
    print(f"Gracias por comprar nuestros productos, usted pago {monto_final} y tiene su descuento fue {monto_descuento} ")
elif monto_compra < 1000 and es_miembro.strip().lower() == 'si':
    descuento = 0.05
    print(monto_compra)
    monto_descuento = monto_compra * descuento
    monto_final = monto_compra- monto_descuento
    print(f"Gracias por comprar nuestros productos, usted pago {monto_final} y tiene su descuento fue {monto_descuento} ")
else:
    monto_final = monto_compra
    monto_descuento= 0
   
    print(f"Gracias por comprar nuestros productos, usted pago {monto_final} y tiene su descuento fue {monto_descuento} ")
print(f"Gracias por comprar nuestros productos ")