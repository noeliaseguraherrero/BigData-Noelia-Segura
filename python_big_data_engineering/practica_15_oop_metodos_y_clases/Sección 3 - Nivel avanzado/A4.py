import math

class Documento:
    # Conjunto de palabras vacías (stopwords) que se filtrarán del texto
    STOPWORDS = {
        "el", "la", "los", "las", "de", "del", "en", "y", "a", "un", "una", 
        "por", "para", "con", "que", "se", "al", "es", "lo", "mi", "tengo", 
        "hay", "cuántos", "cuántas", "cuál", "cómo"
    }

    def __init__(self, id_doc, titulo, texto):
        self.id_doc = id_doc
        self.titulo = titulo
        self.texto = texto

    def terminos(self):
        # 1. Convertir a minúsculas
        texto_limpio = self.texto.lower()
        
        # 2. Eliminar signos de puntuación indicados en el enunciado
        for signo in ".,;:¿?¡!()":
            texto_limpio = texto_limpio.replace(signo, "")

        # 3. Separar en palabras y contar frecuencias filtrando stopwords
        palabras = texto_limpio.split()
        freqs = {}
        for p in palabras:
            if p not in Documento.STOPWORDS:
                freqs[p] = freqs.get(p, 0) + 1

        return freqs

    def __repr__(self):
        return f"Documento({self.id_doc}: {self.titulo})"


class IndiceDocumental:
    def __init__(self):
        # Diccionario privado para almacenar los documentos por id
        self.__docs = {}

    def __iadd__(self, doc):
        # Añade un nuevo objeto Documento al índice
        if isinstance(doc, Documento):
            self.__docs[doc.id_doc] = doc
        return self

    def __len__(self):
        # Devuelve el número de documentos en el índice
        return len(self.__docs)

    def __contains__(self, id_doc):
        # Comprueba si un id de documento existe en el índice
        return id_doc in self.__docs

    @staticmethod
    def similitud(v1, v2):
        # Si alguno de los diccionarios está vacío, la similitud es 0.0
        if not v1 or not v2:
            return 0.0

        # Producto escalar: suma de multiplicar los términos compartidos
        producto_escalar = sum(v1[t] * v2[t] for t in v1 if t in v2)

        # Módulo o norma Euclídea de cada vector usando math.sqrt
        norma_v1 = math.sqrt(sum(v ** 2 for v in v1.values()))
        norma_v2 = math.sqrt(sum(v ** 2 for v in v2.values()))

        denominador = norma_v1 * norma_v2
        if denominador == 0:
            return 0.0

        return producto_escalar / denominador

    def buscar(self, consulta, k=2, umbral=0.1):
        # Pista del enunciado: se crea un Documento temporal para limpiar la consulta igual que los documentos
        doc_consulta = Documento("temp", "", consulta)
        v_cons = doc_consulta.terminos()

        resultados = []
        for doc in self.__docs.values():
            v_doc = doc.terminos()
            sim = IndiceDocumental.similitud(v_cons, v_doc)
            # Solo guardamos resultados si superan o igualan el umbral
            if sim >= umbral:
                resultados.append((doc, round(sim, 3)))

        # Ordenar de mayor a menor puntuación de similitud
        resultados.sort(key=lambda item: item[1], reverse=True)
        # Devolver como máximo los k mejores
        return resultados[:k]


class AsistenteRAG:
    def __init__(self, indice, instrucciones):
        self.indice = indice
        self.instrucciones = instrucciones

    def construir_prompt(self, pregunta, k=2):
        # Busca los documentos más relevantes para la pregunta
        resultados = self.indice.buscar(pregunta, k=k)

        lineas = [f"SISTEMA: {self.instrucciones}"]

        # Si la búsqueda no arroja ningún documento que supere el umbral...
        if not resultados:
            lineas.append("CONTEXTO: (sin documentos relevantes)")
        else:
            lineas.append("CONTEXTO:")
            for doc, _ in resultados:
                lineas.append(f"[{doc.id_doc}] {doc.texto}")

        lineas.append(f"PREGUNTA: {pregunta}")
        return "\n".join(lineas)

    def fuentes(self, pregunta, k=2):
        # Devuelve solo la lista con las claves id_doc de los documentos recuperados
        resultados = self.indice.buscar(pregunta, k=k)
        return [doc.id_doc for doc, _ in resultados]

indice = IndiceDocumental()
indice += Documento("POL-01", "Teletrabajo", "El teletrabajo se permite dos días por semana previa aprobación del responsable.")
indice += Documento("POL-02", "Vacaciones", "Cada empleado dispone de 23 días laborables de vacaciones al año. Las vacaciones se solicitan en el portal.")
indice += Documento("POL-03", "Gastos de viaje", "Los gastos de viaje se reembolsan con ticket. El límite de dieta es de 45 euros por día.")
indice += Documento("POL-04", "Formación", "La empresa financia certificaciones técnicas hasta 1500 euros al año.")
print(len(indice), "POL-03" in indice, "POL-99" in indice)
print(Documento("X", "", "¿Cuántos días de vacaciones tengo al año?").terminos())

for doc, puntuacion in indice.buscar("¿Cuántos días de vacaciones tengo al año?", k=3):
    print(doc, puntuacion)

asistente = AsistenteRAG(indice, "Responde solo con el contexto. Si no está, di que no lo sabes. Cita las fuentes.")
print(asistente.construir_prompt("¿Cuál es el límite de dieta en un viaje?", k=1))
print(asistente.fuentes("¿Cuántos días de vacaciones tengo al año?"))
print(asistente.construir_prompt("¿Hay parking gratuito?"))
print(IndiceDocumental.similitud({"a": 1}, {}))