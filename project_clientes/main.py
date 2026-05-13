from fastapi import FastAPI
from models.clientes import Cliente, ClienteCrear, ClienteEditar, ClienteBase, ClienteEliminar

app= FastAPI()

lista_clientes:list[Cliente]=[]

@app.get("/clientes")
def listar_clientes():
    return{"clientes": lista_clientes}




@app.post("/clientes", response_model= Cliente)
async def crear_clientes (datos_cliente:ClienteCrear):
    cliente_val = Cliente.model_validate(datos_cliente.model_dump())
    cliente_val.id = len (lista_clientes) +1
    lista_clientes.append(cliente_val)
    return cliente_val



@app.put("/clientes/{id}")
def editar_clientes(id:int, datos_cliente: ClienteEditar):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            cliente_val = Cliente.model_validate(datos_cliente.model_dump())
            cliente_val.id = id
            lista_clientes[i]=cliente_val
            
            return {"cliente": "Cliente editado"}



@app.delete("/clientes/{id}")
def eliminar_clientes(id: int, cliente:ClienteEliminar):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            cliente_eliminado = lista_clientes.pop(i)
            return{"clientes":"Cliente eliminado", Cliente_eliminado}

