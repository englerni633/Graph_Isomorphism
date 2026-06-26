#! usr/bin/env python3

#mport matplotlib.pyplot as plt
import networkx as nx
import itertools
import pdb
import time
from copy import copy
import sys
import ReadGraphs
import random


class GraphIsoTester(object):
    def __init__(self, G, H, instance):
        self.instance = instance
        self.G = G
        self.H = H
        self.U = nx.disjoint_union(G, H)
        self.colors = [0]
        self.dict = {}


#------------------------Für den Graphen G-----------------------

    #diese Funktionen sind nicht sehr wichtig, haben die nicht mehr ersetzt

    def change_color_G(self, i, color):
        self.G.node[i]["color"] = color
        return color

    def get_color_G(self, i):
        color = self.G.node[i]["color"]
        return color


    def get_degree_G(self, i):
        degree = nx.degree(self.G, i)
        return degree


    def get_degree_H(self, i):
        degree = nx.degree(self.H, i)
        return degree

    def change_color_H(self, i, color):
        self.H.node[i]["color"] = color
        return color

    def get_color_H(self, i):
        color = self.H.node[i]["color"]
        return color

#------------------------weiter wichtige Funktionen--------------------------
    #Informationen zu den Graphen G und H

    def graph_info_G(self):

        result = ""
        for n in self.G:
            if self.get_degree_G(1) != self.get_degree_G(n):
                result = "Der Graph G ist nicht regulär"
                break
        if result == "":
            print("Der Graph G ist " + str(self.get_degree_G(1)) + " regulär")
        else:
            print(result)

        if nx.is_tree(self.G) == True:
            print("G ist ein Baum")
        else:
            print("G ist kein Baum")
        if nx.is_forest(self.G) == True:
            print("G ist ein Wald")
        else:
            print("G ist kein Wald")

        if nx.cycle_basis(self.G) == []:
            print("G besitzt keinen Kreis")
        else:
            print("G besitzt den/die Kreis(e) " + str(nx.cycle_basis(self.G)))

        print("die zhg- Komponente(n) ist/sind " + str(list(nx.connected_components(self.G))))

        return

    def graph_info_H(self):

        result = ""
        for n in self.H:
            if self.get_degree_H(1) != self.get_degree_H(n):
                result = "Der Graph H ist nicht regulär"
                break
        if result == "":
            print("Der Graph H ist " + str(self.get_degree_H(1)) + " regulär")
        else:
            print(result)

        if nx.is_tree(self.H) == True:
            print("H ist ein Baum")
        else:
            print("H ist kein Baum")
        if nx.is_forest(self.H) == True:
            print("H ist ein Wald")
        else:
            print("H ist kein Wald")

        if nx.cycle_basis(self.H) == []:
            print("H besitzt keinen Kreis")
        else:
            print("H besitzt den/die Kreis(e) " + str(nx.cycle_basis(self.H)))

        print("die zhg- Komponente(n) ist/sind " + str(list(nx.connected_components(self.H))))

        return


# -----is_balanced muss auf belieben zwei Listen von Knoten arbeiten können----------------

    def is_balanced(self): #eine knotenfarbe, 2 graphen
        L1 = []
        L2 = []
        for i in self.G:
            L1.append(self.get_color_G(i))
            L2.append(self.get_color_H(i))
        if sorted(L1) == sorted(L2):
            return True
        return False


#-----------------------------Methoden zu Color_refinement-------------------------------------


    def start_degree(self):         #gibt sortierte Liste der Knotengrade von U
        list = []
        for i in self.U:
            if nx.degree(self.U, i) not in list:
                list.append(nx.degree(self.U, i))

        return sorted(list)


    def initial_coloring(self):         #neue Färbung
        j = 0
        dict={}
        list = self.start_degree()
        for i in list:
            dict[i] = j
            j += 1
        for i in self.U:
            self.U.node[i]["color"] = dict[nx.degree(self.U, i)]
        #print(self.U.node)
        return self.U.node

    def get_colors(self):                               # gibt Liste mit Anfangsfarben: Bsp: [0, 1]
        A = []
        for i in list(self.initial_coloring().values()):
            A.append(i["color"])
        return [i for i in range(max(A))]


    def input_coloring(self, L):                       # L ist Farbliste wobei der i-te Eintrag die Farbe des i-ten Knoten ist
        for i in self.U.nodes():
            self.U.node[i]["color"] = L[i]
        return


    def color_class(self, col):                         #color_class(graph, col) liefert eine Liste aller Knoten gleicher Farbe cclass = [1, 3, 5, 8, 10]
        cclass = []
        for n in self.U.nodes():
            if self.U.node[n]["color"] == col:
                cclass.append(n)
        #print(cclass)
        return cclass

    def coloring(self, L):
        counter = 0
        for k in L:
            for i in k.keys():
                for j in k[i]:
                    self.U.node[j]["color"] = counter
                counter += 1
        return counter

    def check(self, u):
        nodes = list(self.U[u].keys())
        L = []
        for i in nodes:
            L.append(int(self.U.node[i]["color"]))
        L = sorted(L)
        l = ""
        for k in L:
            l += str(k) + "-"
        return l


#-----------------Color-Refinement----------------------------------------------------------


    def refined_coloring(self):        # Liste mit Farben, muss noch übergeben werden
        #pdb.set_trace()
        k1 = -1
        k2 = len(self.get_colors())
        while k1 != k2:
            L = []
            dict = {}
            for i in self.colors:
                #print("Iteriere über Farbe: ", i)
                cclass = self.color_class(i)
                for u in cclass:
                    lu = self.check(u)          # eindeutiger Nachbarschaftsstring
                    if lu in dict:
                        dict[lu].append(u)
                    else:
                        dict[lu] = []
                        dict[lu].append(u)
                #print("In Farbklasse ", i, " gibt es folgende Nachbarschaften:")
                L.append(dict)
                dict = {}
            k1 = k2
            k2 = self.coloring(L)                            # k = neue Anzahl der Farben
            self.colors = [m for m in range(k2)]
        return


 #------split union---------------------------------------------------

    def split_union(self):                              #die neue Färbung der disjunkten Menge wird auf Graphen G und H übertragen
        half = len(self.U.nodes())//2
        for i in range(half):
            self.change_color_G(i, self.U.node[i]["color"])
            self.change_color_H(i, self.U.node[i+half]["color"])
        return

#---------------Einfache Ausgabe der Endfärbung---------------

    def test(self):
        for i in self.U:
            print(i, " Farbe ", self.U.node[i]["color"])

        return

#---------------ausschlussverfahren zu brute iso-------------------------

    def ausschlussverfahren(self):
        if len(self.G.nodes()) != len(self.H.nodes()) or len(self.G.edges()) != len(self.H.edges()):
            print("no iso 'cuz of length of nodes or edges")
            return False
        if self.is_balanced() != True:
            print("no iso 'cuz not balanced")
            return False
        if len(nx.cycle_basis(self.H)) != len(nx.cycle_basis(self.G)):
            print("no iso 'cuz of number cycle")
            return False
        if len(list(nx.connected_components(self.G))) != len(list(nx.connected_components(self.H))):
            print("no iso 'cuz of number components")
            return False
        if self.is_identical() == True:
            print("Beide Graphen sind gleich")
            return True
        else:
            return self.brute_iso()

#---------------------brute iso---------------------------------------------------------------------

    def color_class_G(self, col):         #Farbklasse von G
        cclass_G = []
        for n in self.G.nodes():
            if self.G.node[n]["color"] == col:
                cclass_G.append(n)
        return cclass_G

    def color_class_H(self, col):                        #Farbklasse von H
        cclass_H = []
        for n in self.H.nodes():
            if self.H.node[n]["color"] == col:
                cclass_H.append(n)
        return cclass_H


    def perm(self, l, i):                                                #Permutation EINER Farbklasse
        if len(l[i]) == 1:
            #print("perm", l[i])
            return l[i]
        else:
            #print("perm", list(itertools.permutations(l[i])))
            return list(itertools.permutations(l[i]))

    def string(self, l):            #ist liste!!
        list = []
        if type(l) is int:
            list.append(l)
            return list
        else:
            for i in l:
                list.append(i)
            return list


    def is_identical(self):                             #Gleichheit der Graphen
        if self.G.order() != self.H.order():
            return False
        if self.G.edges() == self.H.edges():
            return True
        else:
            return False


    def easy_list(self, list_H):                                                     #Einfache Liste von H
        easy_list_H = []                                                                #für die Einfachkeit her auch wenn es wieder die Laufzeit erhöht (O(len(list)))
        for i in range(len(list_H)):
            for j in range(len(list_H[i])):
                easy_list_H.append(list_H[i][j])
        return easy_list_H
                                                                                             #Dict mit den Knoten und den dazugehörigen Perm.
    def node_dict(self, perm_result, easy_list_H, i):
        dict = {}
        for j in perm_result[i]:
            dict[easy_list_H[j]] = perm_result[i][j]
        return dict


    def edge_change(self, dict):                                                                             #Wechsel der Kanten mit Hilfe des Dict
        edgeH1 = []                                                                                           #und Überprüfung der Gleichheit
        for i in self.H.edges():
            k = dict[i[0]]
            j = dict[i[1]]
            edgeH1.append((k, j))
        H1 = nx.Graph()
        H1.add_edges_from(edgeH1)
        if self.G.order() != H1.order():
            return False
        if sorted(self.G.edges()) == sorted(H1.edges()):
            #print("Kanten von H: ", H1.edges(), "nach der Permutation mit dem angegebenen Dict. zwei Zeilen drunter")
            return True
        else:
            return False

    def create_perm(self, list):                                     #Erstellt alle möglichen Permutationen!
        perm_save = []                                                  #Bsp: [[1, 2], [2, 1]]
        for i in range(len(list)):
            x = (self.perm(list, i))
            perm_result = []
            for j in range(len(x)):
                y = self.string(x[j])
                if perm_save == []:
                    perm_result += perm_save + [y]
                for m in range(len(perm_save)):
                    perm_result += [perm_save[m] + y]
            perm_save = perm_result
        #print(perm_result)
        return perm_result


    def brute_iso(self):
        color_G = {}
        color_H = {}
        for i in range(len(self.G.nodes())):
            color_G[i] = self.color_class_G(i)  ##Nach Farbklasse sortieren Listen!
            color_H[i] = self.color_class_H(i)
        list_G = list(color_G.values())
        list_H = list(color_H.values())
        easy_list_H = self.easy_list(list_H)
        print(easy_list_H)
        perm_result = self.create_perm(list_G)
        for i in range(len(perm_result)):
            dict = self.node_dict(perm_result, easy_list_H, i)
            if self.edge_change(dict) == True:
                print("Der Graph H wird mit Hilfe des folgenden Dictionaries, welches die Permutation der einzelnen Knoten von H angibt, gleich dem Graph von G:")
                print(dict)
                return True
        return False


#-----------------Visualisierung------------------------------------------

    def visual(self):
        fig = plt.figure()

        fig.add_subplot(211)

        pos = nx.spring_layout(self.G)
        labels = {}
        nx.draw_networkx_nodes(self.G, pos, node_color = "w")
        nx.draw_networkx_edges(self.G, pos, edge_color = "b")
        for n in self.G:
            labels[n] = '$' + str(n) + '$'
            nx.draw_networkx_labels(self.G, pos, font_size = 16)

        fig.add_subplot(212)

#noch zu einbauen für bessere visualisierung
#posititon +labels
#block fuer fenster


        labels = {}
        nx.draw_networkx_nodes(self.H, pos, node_color = "w")
        nx.draw_networkx_edges(self.H, pos, edge_color = "r")
        for n in self.H:
            labels[n] = '$' + str(n) + '$'
            nx.draw_networkx_labels(self.H, pos, font_size = 16)



        return plt.show()


#----------------------Create Isomorph Graph-------------------------------

def relabel_graph(G):
    nodes, n = G.nodes(), G.number_of_nodes()
    print(nodes)
    random.shuffle(nodes)
    print(nodes)
    permutation = dict(zip([i for i in range(1, n+1)], nodes))
    print(permutation)
    nx.relabel_nodes(G, permutation)
    print(G.edges())
    return G


#-----------------------Output----------------------------------------------



def Ausgabe(Objekt):
    print("")
    print("Infos zu Graph G:")
    Objekt.graph_info_G()
    print("")
    print("Infos zu Graph H:")
    Objekt.graph_info_H()
    print("")
    Objekt.initial_coloring()
    Objekt.colors = Objekt.get_colors()         # Instance erhält die initiale Farbenliste [0, 1, ...,k-1]
    Objekt.refined_coloring()
    print("Stabile Färbung nach Color Refinement:")
    Objekt.test()
    Objekt.split_union()
    print("")
    print("Brute-Iso gibt (True/False) für den Iso-Speed-Test aus:")
    print(Objekt.ausschlussverfahren())
    print("")
    print("Und wie sehen die Graphen aus?") # Hmmm naja
    #print(Objekt.visual())                  # bringt nix bei grossen Graphen!



#---------------------------------------ein Teil der Testinstanzen-----------------------------

H=nx.Graph()
I=nx.Graph()
J=nx.Graph()

edgeH = [(0, 5), (1, 5), (1, 3), (2, 14), (2, 8), (2, 5), (3, 10), (3, 9), (3, 7), (4, 5), (4, 6), (4, 12), (4, 7), (4, 13), (5, 11), (5, 14), (6, 8), (7, 13), (8, 9), (8, 10), (9, 13), (9, 12), (10, 11), (10, 14)]
edgeI = [(0, 1), (0, 2), (0, 8), (0, 4), (1, 5), (1, 9), (1, 3), (2, 11), (2, 13), (2, 3), (3, 14), (3, 12), (4, 5), (4, 6), (5, 6), (6, 7), (6, 9), (6, 12), (6, 10), (8, 10), (10, 11), (10, 13), (10, 14), (13, 14)]
edgeJ = [(0, 1), (0, 2), (0, 5), (0, 10), (1, 3), (1, 6), (1, 11), (2, 14), (3, 14), (4, 14), (5, 7), (5, 6), (6, 7), (7, 8), (7, 9), (7, 14), (8, 10), (9, 11), (10, 11), (10, 12), (11, 13), (12, 13), (12, 14), (13, 14)]

H.add_nodes_from([n for n in range(15)], color = "1")
I.add_nodes_from([n for n in range(15)], color = "1")
J.add_nodes_from([n for n in range(15)], color = "1")

H.add_edges_from(edgeH)
I.add_edges_from(edgeI)
J.add_edges_from(edgeJ)

NIso03 = GraphIsoTester(H, J, "NIso03")
Iso05 = GraphIsoTester(H, I, "Iso05")



K=nx.Graph()
L=nx.Graph()

edgeK = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4)]
edgeL = [(0, 1), (0, 4), (1, 2), (1, 4), (2, 3), (2, 4), (3, 4)]

K.add_nodes_from([n for n in range(5)], color = "1")
L.add_nodes_from([n for n in range(5)], color = "1")

K.add_edges_from(edgeK)
L.add_edges_from(edgeL)

Iso06 = GraphIsoTester(K, L, "Iso06")


A=nx.Graph()
B=nx.Graph()

edgeA = [(0,1),(0,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,7),(6,7),(6,3),(7,3),(2,6),(1,5)]
edgeB = [(0,1),(0,2),(1,3),(2,3),(0,4),(4,1),(4,5),(4,6),(5,7),(6,7),(6,3),(7,3),(2,6),(1,5)]


A.add_nodes_from([n for n in range(8)], color = "1")
B.add_nodes_from([n for n in range(8)], color = "1")

A.add_edges_from(edgeA)
B.add_edges_from(edgeB)

NIso02 = GraphIsoTester(A, B, "NIso02")

Y = nx.petersen_graph()
X = nx.petersen_graph()

Iso07 = GraphIsoTester(Y, X, "Iso07")



triang = ReadGraphs.ReadGraphs("triang")
G = triang.graphs[1]

H = relabel_graph(G)

Iso = GraphIsoTester(triang.graphs[1], H, "Iso")
print(Iso.is_identical())
#Ausgabe(Iso)


#Ausgabe(Iso05)
#Ausgabe(Iso06)
#Ausgabe(NIso02)
#Ausgabe(NIso03)
#Ausgabe(Iso07)

#andere Testinstanz auf Instance.py
