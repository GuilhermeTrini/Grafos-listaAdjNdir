from bibgrafo.grafo_lista_adj_nao_dir import GrafoListaAdjacenciaNaoDirecionado
from bibgrafo.grafo_errors import *


class MeuGrafo(GrafoListaAdjacenciaNaoDirecionado):

    def vertices_nao_adjacentes(self):
        '''
        Provê um conjunto de vértices não adjacentes no grafo.
        O conjunto terá o seguinte formato: {X-Z, X-W, ...}
        Onde X, Z e W são vértices no grafo que não tem uma aresta entre eles.
        :return: Um objeto do tipo set que contém os pares de vértices não adjacentes
        '''

        lista = set()

        for i in self.vertices:
            verticesadj = []
            for j in self.arestas:
                if i == self.arestas[j].v1:
                    verticesadj.append(self.arestas[j].v2)
                elif i == self.arestas[j].v2:
                    verticesadj.append(self.arestas[j].v1)
            
            for v in self.vertices:
                if v not in verticesadj and v != i and (v.rotulo + "-" + i.rotulo) not in lista:
                    verticesnadj = (i.rotulo + "-" + v.rotulo)
                    lista.add(verticesnadj)

        return lista


    def ha_laco(self):
        '''
        Verifica se existe algum laço no grafo.
        :return: Um valor booleano que indica se existe algum laço.
        '''
        for a in self.arestas:
            if self.arestas[a].v1 == self.arestas[a].v2:
                return True
        return False

    def grau(self, V=''):
        '''
        Provê o grau do vértice passado como parâmetro
        :param V: O rótulo do vértice a ser analisado
        :return: Um valor inteiro que indica o grau do vértice
        :raises: VerticeInvalidoError se o vértice não existe no grafo
        '''
        existe = False
        for i in range(len(self.vertices)):
            if V == self.vertices[i].rotulo:
                existe = True
                break

        if not existe:
            raise VerticeInvalidoError('Vértice não existe no grafo ou formato inválido')

        grau = 0
        for i in self.arestas:
            if V == self.arestas[i].v1.rotulo:
                grau += 1
            if V == self.arestas[i].v2.rotulo:
                grau += 1

        return grau



    def ha_paralelas(self):
        '''
        Verifica se há arestas paralelas no grafo
        :return: Um valor booleano que indica se existem arestas paralelas no grafo.
        '''
        cont = 0
        for a in self.arestas:
            for r in self.arestas:
                if self.arestas[r] == self.arestas[a]:
                    cont += 1
            if cont >= 2:
                return True
            cont = 0
        return False

    def arestas_sobre_vertice(self, V):
        '''
        Provê uma lista que contém os rótulos das arestas que incidem sobre o vértice passado como parâmetro
        :param V: Um string com o rótulo do vértice a ser analisado
        :return: Uma lista os rótulos das arestas que incidem sobre o vértice
        :raises: VerticeInvalidoException se o vértice não existe no grafo
        '''
        existe = False
        for i in range(len(self.vertices)):
            if V == self.vertices[i].rotulo:
                existe = True
                break

        if not existe:
            raise VerticeInvalidoError("Vértice não existe no gráfico")
            
        lista = set()
        for a in self.arestas:
            if V == self.arestas[a].v1.rotulo or V == self.arestas[a].v2.rotulo:
                lista.add(a)
        return lista

    def eh_completo(self):
        '''
        Verifica se o grafo é completo.
        :return: Um valor booleano que indica se o grafo é completo
        '''

        if self.ha_paralelas() or self.ha_laco() or self.vertices_nao_adjacentes() != set():
            return False
        return True