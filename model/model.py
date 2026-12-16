import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._lista_geni = []
        self._dizionario_geni = {}
        self._grafo = None


    # Legge i geni dal database, solo la prima volta
    def _leggi_geni(self):
        if len(self._lista_geni) == 0:
            self._lista_geni = DAO.read_all_genes()
            for g in self._lista_geni:  # Dalla lista costruisco anche il dizionario
                self._dizionario_geni[g.id_gene] = g


    # ESERCIZIO 1, GIÀ IMPLEMENTATO: costruzione del grafo.
    # Legge tutte le righe di interazione dal database ed elimina in Python
    # gli autoanelli e le coppie già inserite nell'altro verso
    def createGraph(self):
        self._leggi_geni()

        if self._grafo is not None:
            return self._grafo

        grafo = nx.Graph()
        grafo.add_nodes_from(self._lista_geni)

        for row in DAO.read_all_raw_interactions():
            gene1 = self._dizionario_geni[row["id_gene1"]]
            gene2 = self._dizionario_geni[row["id_gene2"]]
            if gene1 == gene2:  # Un gene che interagisce con se stesso: non è un arco
                continue
            if not grafo.has_edge(gene1, gene2):  # Se la coppia c'è già (nell'altro verso) non la inserisco di nuovo
                grafo.add_edge(gene1, gene2, correlazione=float(row["correlazione"]))

        self._grafo = grafo
        return self._grafo


    def ricerca_cammino(self, gene_sorgente, soglia):
        """
        ESERCIZIO 2: ricerca ricorsiva del cammino di costo massimo.
        :param gene_sorgente: il gene da cui partire
        :param soglia: soglia minima (esclusa) del peso degli archi
        :return: una tupla (cammino, costo), dove cammino è una lista di Gene.
                 Se non si può percorrere alcun arco, ([gene_sorgente], 0).
        """
        # TODO

        #Cammino massimo quindi > e si inizializza a 0 il costo iniziale su cui si ricorrà

        self._best_path = [gene_sorgente]
        self._best_cost = 0

        if self._grafo is None or gene_sorgente not in self._grafo:
            return self._best_path, self._best_cost

        parziale = [gene_sorgente]
        self._ricorsione(parziale,0.0,soglia)

        return self._best_path, self._best_cost


    def _ricorsione(self, parziale,costo_corrente,soglia):

        if costo_corrente > self._best_cost:
            self._best_cost = costo_corrente
            self._best_path = list(parziale)

        last = parziale[-1]
        for vicino in self._grafo.neighbors(last):
            peso = self._grafo[last][vicino]["correlazione"]

            if peso > soglia and vicino not in parziale:

                    parziale.append(vicino)
                    self._ricorsione(parziale,costo_corrente + peso,soglia)
                    parziale.pop()




