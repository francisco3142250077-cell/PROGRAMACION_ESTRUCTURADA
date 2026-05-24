def borrarPantalla():
    print("\033c")

def ventaAutos(opc,autos,acum_pv):
    borrarPantalla()
    while opc=="S":
        #Entrada
        marca=input("marca: ").strip().upper()
        origen=input("origen: ").strip().upper()
        costo=float(input("costo: $"))

        #Proceso 1
        """
        if origen=="ALEMANIA":
            #impuesto=0.20
            #impuesto_pesos=costo*0.20
            #pv=impuesto_pesos+costo

        if origen=="JAPON":
            #impuesto=0.20
            #impuesto_pesos=costo*0.30
            #pv=impuesto_pesos+costo"
        """

        #Proceso 2
        #impuesto=0
        if origen=="ALEMANIA":
            impuesto=0.20
        elif origen=="JAPON":
            impuesto=0.30
        elif origen=="ITALIA":
            impuesto=0.15
        elif origen=="USA":
            impuesto=0.08
        else:
            impuesto=0

        impuesto_pesos=costo*impuesto
        pv=impuesto_pesos+costo

        #Salida
        print=(f"el impuesto pagar es: ${impuesto_pesos}")
        print=(f"el precio de venta es: ${pv}")

        autos=+1
        acum_pv+=pv

        opc=print("Deseas otra captura? (S/N)").upper().strip()
    return autos,acum_pv

AUTOS=0
ACUM_PV=0
OPC="S"    
tot_autos,acum_precios=ventaAutos(OPC,AUTOS,ACUM_PV)
print(f"El total de los vehiculos ingresados es: {tot_autos} \n y el monto total de los precios de venta es: ${acum_precios}")

ventaAutos()