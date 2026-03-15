from enum import Enum
import inspect
import igraph as ig
import random
from random import randint

class NodeType(Enum):
	VAR   = 1
	FUNCT = 2
	CONST = 3


f1 = lambda x,y:x+y
f2 = lambda x,y:x*y

functions = {'sum':{"func" : f1, "arity" : 2},
             'mul':{"func" : f2, "arity" : 2}}

variables = {'x':2,
			 			 'y':7}
nodos = []
def FullMethod(functions, variables, max_d):

	if max_d==0:
		var = Node(NodeType.VAR, random.choice(list(variables.keys())))
		nodos.append(var)
		return Node(NodeType.VAR, random.choice(list(variables.keys())))

	function = random.choice(list(functions.keys()))
	print(function)
	for i in range(functions[function]["arity"]):
		print("iteracion arity")
		hijos = FullMethod(functions, variables, max_d-1)
	nodos.append(hijos)
	print(hijos.evaluate())
	return Node(NodeType.FUNCT, function, hijos)


def NewNode():
	#HACER NUEVOS NODOS
	#CREO QUE PUEDO GUARDARLOS EN UNA LISTA PARA LUEGO CONECTARLOS
	pass
class Node:
	def __init__(self, type,value,childs=[]):

		# if type==NodeType.FUNCT:
		# 	n_args = len(inspect.signature(functions[value]["func"]).parameters)
		# 	assert len(childs)==n_args, f'The number of childs must match the function signature {value} ({n_args})'

		self.id = randint(0,10000000)
		self.type  = type
		self.value = value
		self.childs = childs
		self.cache = None

	def evaluate(self):
		if self.type == NodeType.FUNCT:
			function = functions[self.value]["func"]
			return function(*[c.evaluate() for c in self.childs])
		elif self.type == NodeType.VAR:
			return variables[self.value]

		elif self.type == NodeType.CONST:
			return self.value

	def plot(self,is_top=False,parent=0):
		repr = [ (self.type,self.value, self.id, parent) ]
		for child in self.childs:
			repr = repr + child.plot(parent=self.id)
		return repr

#Nod = FullMethod(functions, variables, 3)
#Nod.evaluate()
#3 cosas By andres
# 1.- Es necesario crear nodos sin definir hijos
# 2.- Definir clases y enums (Forza al ususarioa hacer las cosas bien x.x)
# 3.- bakan ;D hacer nodos

n7 = Node(NodeType.VAR,'x')
n6 = Node(NodeType.CONST,5)

n5 = Node(NodeType.CONST,2)
n4 = Node(NodeType.FUNCT,'sum',[n6,n7])
n3 = Node(NodeType.FUNCT,'mul',[n4,n5])
n2 = Node(NodeType.VAR,'y')
n1 = Node(NodeType.FUNCT,'sum',[n2,n3])
n1.evaluate()

nodos = n1.plot()

ids_to_idx = { nodo[2]:idx for nodo,idx in zip(nodos,range(len(nodos))) }
idx_to_label = { idx:nodo[1] for nodo,idx in zip(nodos,range(len(nodos))) }

labels = []
connections = []
for nodo in nodos:
	idx_nodo = ids_to_idx[nodo[2]]
	if nodo[3]!=0:
		idx_parent = ids_to_idx[nodo[3]]
		connections.append( (idx_nodo,idx_parent) )
	labels.append( idx_to_label[idx_nodo] )



g = ig.Graph(n=len(nodos),edges=connections,directed=True)

ig.plot(g,layout='auto',
        vertex_size=40,
        vertex_color='white',
        vertex_label=labels
        )
