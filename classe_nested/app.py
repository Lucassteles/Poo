# class Carro: 
#     print('Este é o carro 1') 

# class Carro: 
#     print('Este é o carro 2') 


# Classe principal
class Computador:
    def __init__(self, modelo, gpu_nome, gpu_memoria,
                 cpu_nome, cpu_cores, cpu_clock):

        self.modelo = modelo
        self.gpu = self.GPU(gpu_nome, gpu_memoria)
        self.cpu = self.CPU(cpu_nome, cpu_cores, cpu_clock)

    def mostrar_configuracao(self):
        print(f'Computador: {self.modelo}')
        self.gpu.mostrar_gpu()
        self.cpu.mostrar_cpu()

    # Classe interna GPU
    class GPU:
        def __init__(self, nome, memoria_gb):
            self.nome = nome
            self.memoria_gb = memoria_gb

        def mostrar_gpu(self):
            print(f'GPU: {self.nome} - {self.memoria_gb} GB')

    # Classe interna CPU
    class CPU:
        def __init__(self, nome, cores, clock_ghz):
            self.nome = nome
            self.cores = cores
            self.clock_ghz = clock_ghz

        def mostrar_cpu(self):
            print(f'CPU: {self.nome} - {self.cores} núcleos - {self.clock_ghz} GHz')


# Criação do objeto
pc1 = Computador(
    'Dell XPS',
    'NVIDIA RTX 4090',
    24,
    'Intel Core i9-13900K',
    24,
    5.8
)

# Exibir configurações
pc1.mostrar_configuracao()