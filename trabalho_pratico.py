class Processo:
    def __init__(self, pid):
        self.pid = pid
        self.relogio = 0
        print(f"Processo P{self.pid} criado. Relogio inicial: {self.relogio}")

    def evento_interno(self):
        self.relogio += 1
        print(f"[P{self.pid}] Evento Interno -> Relogio: {self.relogio}")
        
    def enviar_mensagem(self, destinatario):
        self.relogio += 1
        timestamp_msg = self.relogio
        print(f"[P{self.pid}] Enviando msg para P{destinatario.pid} -> Relogio: {self.relogio} (Timestamp da msg: {timestamp_msg})")
        return timestamp_msg

    def receber_mensagem(self, remetente_pid, timestamp_msg):
        print(f"[P{self.pid}] Recebeu msg de P{remetente_pid} (Ts: {timestamp_msg})", end="")
        
        self.relogio = max(self.relogio, timestamp_msg)
        
        self.relogio += 1
        
        print(f" -> Relogio ajustado para: {self.relogio}")

def simular_lamport():
    p1 = Processo(1)
    p2 = Processo(2)
    p3 = Processo(3)
    
    print("\n--- INICIO DA SIMULACAO ---\n")
    
    p1.evento_interno()
    
    ts_p2_p3 = p2.enviar_mensagem(p3)
    
    p3.receber_mensagem(p2.pid, ts_p2_p3)
    
    ts_p1_p2 = p1.enviar_mensagem(p2)

    p3.evento_interno()
    
    p2.receber_mensagem(p1.pid, ts_p1_p2)

    ts_p2_p1 = p2.enviar_mensagem(p1)

    p1.receber_mensagem(p2.pid, ts_p2_p1)
    
    print("\n--- ESTADO FINAL DOS RELOGIOS ---\n")
    print(f"Processo P1 Relogio: {p1.relogio}")
    print(f"Processo P2 Relogio: {p2.relogio}")
    print(f"Processo P3 Relogio: {p3.relogio}")

simular_lamport()