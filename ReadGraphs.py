#! usr/bin/env python3
import os
import networkx as nx

class ReadGraphs(object):

    # Instanziierungsbeispiel: test = ReadGraphs("triang")

    def __init__(self, n, g = []):
        self.name = n
        self.path = os.getcwd() + "/Graphs/" + n +  "/"
        self.files = os.listdir(self.path)
        self.graphs = g

    # liefert Liste von file-Objekten:
    
    def open_files(self): 
        fobjects = []
        for i in self.files:
            fobjects.append(open(i))
        return fobjects
        
    # erstellt Graph aus i-ter Datei:
        
    def make_graph(self, i):
        wd = os.getcwd()
        os.chdir(self.path)
        edges = []
        fobjects = self.open_files()
        infos = fobjects[i].readline().split()
        n, m = int(infos[2]), int(infos[3])
        for line in fobjects[i]:  
            sline = line.split()
            edges.append((int(sline[1]), int(sline[2])))
        G = nx.Graph()
        G.add_edges_from(edges)
        os.chdir(wd)
        return G
        
    # erstellt Liste aller Graphen eines Typs:

    def graph_list(self):
        for i in range(len(self.files)):
            self.graphs.append(self.make_graph(i))
        return
    
    
        
    
        
test = ReadGraphs("triang")
#    def __init__(self, G, H, instance):
print(test.path)
print(os.getcwd())

test.graph_list()
H = nx.Graph()
#t = GraphIsoTester(test.graphs[1], H, test)
#print(test.graphs[1].edges())
#t.refined_coloring()
#for i in test.graphs[1].nodes():
 #   print("Knoten " + str(i) + " hat Farbe: " + test.graphs[1].node[i]["color"])
	
		
					
