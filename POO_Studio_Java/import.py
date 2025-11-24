import os
import http.server
import socketserver
import subprocess
import json
import sys
import shutil
from urllib.parse import urlparse, parse_qs

# ============================================================================
# CONFIGURAÇÃO
# ============================================================================
SERVER_PORT = 8000
PROJECT_NAME = "POO_Studio_Java"
SRC_DIR = "src"

# ============================================================================
# MAPA DE CLASSES JAVA
# ============================================================================
java_sources = {
    "Pessoa.java": """public class Pessoa {
    private String nome;
    private int idade;

    public void setNome(String nome) { this.nome = nome; }
    public void setIdade(int idade) { 
        if (idade >= 0) this.idade = idade; 
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Pessoa p = new Pessoa();
        p.setNome(args[0]);
        p.setIdade(Integer.parseInt(args[1]));
        System.out.println("> Registro: " + p.nome + " | " + p.idade + " anos.");
    }
}""",

    "Cachorro.java": """public class Cachorro {
    String nome, raca;

    public void latir() {
        System.out.println(nome + " (" + raca + ") diz: Au au!");
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Cachorro dog = new Cachorro();
        dog.nome = args[0];
        dog.raca = args[1];
        dog.latir();
    }
}""",

    "Produto.java": """public class Produto {
    private String nome;
    private double preco;
    private int quantidade;

    public Produto(String nome, double preco, int quantidade) {
        this.nome = nome;
        this.preco = (preco >= 0) ? preco : 0;
        this.quantidade = (quantidade >= 0) ? quantidade : 0;
    }

    public double getValorTotal() {
        return preco * quantidade;
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        try {
            String n = args[0];
            double p = Double.parseDouble(args[1]);
            int q = Integer.parseInt(args[2]);

            Produto prod = new Produto(n, p, q);
            System.out.printf("Produto: %s\\nPreço Unit: R$ %.2f\\nEstoque: %d\\nTotal: R$ %.2f\\n", 
                prod.nome, prod.preco, prod.quantidade, prod.getValorTotal());
        } catch (NumberFormatException e) {
            System.out.println("Erro: Verifique os números digitados.");
        }
    }
}""",

    "Livro.java": """public class Livro {
    String titulo, autor;

    public Livro(String titulo, String autor) {
        this.titulo = titulo;
        this.autor = autor;
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Livro l = new Livro(args[0], args[1]);
        System.out.println("Livro cadastrado: '" + l.titulo + "' por " + l.autor);
    }
}""",

    "Carro.java": """public class Carro {
    String modelo;
    int ano;

    public void acelerar() { System.out.println(modelo + " acelerando... Vrum!"); }
    public void frear() { System.out.println(modelo + " freando..."); }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Carro c = new Carro();
        c.modelo = args[0];
        c.ano = Integer.parseInt(args[1]);
        
        String acao = args[2].toLowerCase();
        if (acao.contains("acel")) c.acelerar();
        else c.frear();
    }
}""",

    "Circulo.java": """public class Circulo {
    double raio;

    public double getArea() { return Math.PI * Math.pow(raio, 2); }
    public double getCircunferencia() { return 2 * Math.PI * raio; }

    public static void main(String[] args) {
        if (args.length < 1) return;
        Circulo c = new Circulo();
        c.raio = Double.parseDouble(args[0]);
        System.out.printf("Raio: %.2f | Área: %.2f | Circunferência: %.2f\\n", c.raio, c.getArea(), c.getCircunferencia());
    }
}""",

    "Retangulo.java": """public class Retangulo {
    double base, altura;

    public double getArea() { return base * altura; }
    public double getPerimetro() { return 2 * (base + altura); }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Retangulo r = new Retangulo();
        r.base = Double.parseDouble(args[0]);
        r.altura = Double.parseDouble(args[1]);
        System.out.println("Retângulo [" + r.base + "x" + r.altura + "]");
        System.out.println("Área: " + r.getArea());
        System.out.println("Perímetro: " + r.getPerimetro());
    }
}""",

    "Funcionario.java": """public class Funcionario {
    String nome, cargo;
    double salario;

    public void aumentarSalario(double porcentagem) {
        this.salario += this.salario * (porcentagem / 100);
    }

    public static void main(String[] args) {
        if (args.length < 4) return;
        Funcionario f = new Funcionario();
        f.nome = args[0];
        f.cargo = args[1];
        f.salario = Double.parseDouble(args[2]);
        double aumento = Double.parseDouble(args[3]);

        System.out.println("Funcionário: " + f.nome + " | Salário Atual: " + f.salario);
        f.aumentarSalario(aumento);
        System.out.println(">>> Aplicando aumento de " + aumento + "%");
        System.out.println("Novo Salário: R$ " + f.salario);
    }
}""",

    "ContaBancaria.java": """public class ContaBancaria {
    private String titular;
    private double saldo;

    public ContaBancaria(String titular) {
        this.titular = titular;
        this.saldo = 0.0;
    }

    public void depositar(double valor) {
        if (valor > 0) {
            saldo += valor;
            System.out.println("+ Depósito: R$ " + valor);
        }
    }

    public void sacar(double valor) {
        if (valor > 0 && valor <= saldo) {
            saldo -= valor;
            System.out.println("- Saque: R$ " + valor);
        } else {
            System.out.println("x Saque negado (Saldo insuficiente ou valor inválido)");
        }
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        ContaBancaria conta = new ContaBancaria(args[0]);
        System.out.println("Conta de: " + args[0]);
        
        conta.depositar(Double.parseDouble(args[1]));
        conta.sacar(Double.parseDouble(args[2]));
        
        System.out.println("=== Saldo Final: R$ " + conta.saldo + " ===");
    }
}""",

    "Aluno.java": """public class Aluno {
    String nome;
    double n1, n2;

    public Aluno(String nome, double n1, double n2) {
        this.nome = nome;
        this.n1 = n1;
        this.n2 = n2;
    }

    public double getMedia() { return (n1 + n2) / 2.0; }

    public String getSituacao() {
        double m = getMedia();
        if (m >= 7) return "Aprovado";
        if (m >= 5) return "Recuperação";
        return "Reprovado";
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Aluno a = new Aluno(args[0], Double.parseDouble(args[1]), Double.parseDouble(args[2]));
        System.out.printf("Aluno: %s | Média: %.1f | Status: %s\\n", a.nome, a.getMedia(), a.getSituacao());
    }
}""",

    "Temperatura.java": """public class Temperatura {
    double celsius;

    public double toFahrenheit() { return (celsius * 1.8) + 32; }
    public double toKelvin() { return celsius + 273.15; }

    public static void main(String[] args) {
        if (args.length < 1) return;
        Temperatura t = new Temperatura();
        t.celsius = Double.parseDouble(args[0]);
        System.out.println(t.celsius + "°C é igual a:");
        System.out.println("-> " + t.toFahrenheit() + " °F");
        System.out.println("-> " + t.toKelvin() + " K");
    }
}""",

    "Cliente.java": """public class Cliente {
    private String cpf;

    public void setCpf(String cpf) {
        String limpo = cpf.replaceAll("[^0-9]", "");
        if (limpo.length() == 11) {
            this.cpf = limpo;
            System.out.println("CPF Válido: " + this.cpf);
        } else {
            System.out.println("CPF Inválido (Deve ter 11 dígitos).");
        }
    }

    public static void main(String[] args) {
        if (args.length < 1) return;
        new Cliente().setCpf(args[0]);
    }
}""",

    "Estoque.java": """public class Estoque {
    int quantidade, minimo;

    public Estoque(int qtd, int min) {
        this.quantidade = qtd;
        this.minimo = min;
    }

    public void atualizar(int valor) {
        this.quantidade += valor;
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Estoque e = new Estoque(Integer.parseInt(args[0]), Integer.parseInt(args[1]));
        int mov = Integer.parseInt(args[2]);
        
        System.out.println("Estoque Inicial: " + e.quantidade);
        System.out.println("Movimento: " + (mov > 0 ? "+" : "") + mov);
        e.atualizar(mov);
        
        System.out.println("Estoque Final: " + e.quantidade);
        if (e.quantidade < e.minimo) System.out.println("ALERTA: Abaixo do mínimo!");
    }
}""",

    "Data.java": """public class Data {
    int d, m, a;

    public Data(int dia, int mes, int ano) {
        if (validar(dia, mes, ano)) {
            this.d = dia; this.m = mes; this.a = ano;
            System.out.println("Data criada: " + this);
        } else {
            System.out.println("Data inválida fornecida.");
        }
    }

    private boolean validar(int d, int m, int a) {
        return (d >= 1 && d <= 31) && (m >= 1 && m <= 12) && (a >= 1900 && a <= 2100);
    }

    public String toString() { return d + "/" + m + "/" + a; }

    public static void main(String[] args) {
        if (args.length < 3) return;
        new Data(Integer.parseInt(args[0]), Integer.parseInt(args[1]), Integer.parseInt(args[2]));
    }
}""",

    "FuncionarioBeneficios.java": """public class FuncionarioBeneficios {
    double salarioBase;
    boolean vt, va;

    public double calcularLiquido() {
        double total = salarioBase;
        if (vt) total -= (salarioBase * 0.06);
        if (va) total += 300.0;
        return total;
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        FuncionarioBeneficios f = new FuncionarioBeneficios();
        f.salarioBase = Double.parseDouble(args[0]);
        f.vt = Boolean.parseBoolean(args[1]);
        f.va = Boolean.parseBoolean(args[2]);
        
        System.out.println("Base: " + f.salarioBase);
        System.out.println("Líquido a Receber: R$ " + f.calcularLiquido());
    }
}""",

    "Animal.java": """public class Animal {
    String nome, tipo;
    int idade = 0;

    public void aniversario() { idade++; }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Animal a = new Animal();
        a.nome = args[0];
        a.tipo = args[1];
        int anosPassados = Integer.parseInt(args[2]);

        for(int i=0; i<anosPassados; i++) a.aniversario();
        
        System.out.println(a.nome + " (o " + a.tipo + ") agora tem " + a.idade + " anos.");
    }
}""",

    "Calculadora.java": """public class Calculadora {
    public static void main(String[] args) {
        if (args.length < 2) return;
        double a = Double.parseDouble(args[0]);
        double b = Double.parseDouble(args[1]);

        System.out.println("Operações com " + a + " e " + b + ":");
        System.out.println("Soma: " + (a+b));
        System.out.println("Subtração: " + (a-b));
        System.out.println("Multiplicação: " + (a*b));
        System.out.println("Divisão: " + (b != 0 ? (a/b) : "Indefinida"));
    }
}""",

    "NotaEscolar.java": """public class NotaEscolar {
    public static void main(String[] args) {
        if (args.length < 1) return;
        double n = Double.parseDouble(args[0]);
        String c = "Insuficiente";
        
        if (n >= 9) c = "Excelente";
        else if (n >= 7) c = "Bom";
        else if (n >= 5) c = "Regular";

        System.out.println("Nota: " + n + " -> Conceito: " + c);
    }
}""",

    "ContadorSimples.java": """public class ContadorSimples {
    int valor = 0;
    public static void main(String[] args) {
        if (args.length < 2) return;
        int inc = Integer.parseInt(args[0]);
        int dec = Integer.parseInt(args[1]);
        
        ContadorSimples c = new ContadorSimples();
        c.valor += inc;
        c.valor -= dec;
        
        System.out.println("Contador (+" + inc + " -" + dec + ") = " + c.valor);
    }
}""",

    "Lampada.java": """public class Lampada {
    boolean ligada;
    int potencia;

    public static void main(String[] args) {
        if (args.length < 2) return;
        Lampada l = new Lampada();
        l.potencia = Integer.parseInt(args[0]);
        String acao = args[1].toLowerCase();
        
        if (acao.equals("ligar")) l.ligada = true;
        
        System.out.println("Lâmpada " + l.potencia + "W está: " + (l.ligada ? "LIGADA" : "DESLIGADA"));
    }
}""",

    "QuizTeorico.java": """public class QuizTeorico {
    public static void main(String[] args) {
        if (args.length < 1) return;
        int q = Integer.parseInt(args[0]);
        System.out.println("--- Gabarito Questão " + q + " ---");
        
        switch(q) {
            case 26:
                System.out.println("a) F | b) V | c) V | d) F | e) V | f) V");
                break;
            case 27:
                System.out.println("a) V (Encapsulamento protege dados)");
                System.out.println("b) F (Get/Set são públicos)");
                System.out.println("c) V (Validamos no setter)");
                break;
            case 28:
                System.out.println("a) F | b) V | c) V | d) V | e) V | f) V");
                break;
            default:
                System.out.println("Questão desconhecida. Tente 26, 27 ou 28.");
        }
    }
}""",

    "ProdutoCorrigido.java": """public class ProdutoCorrigido {
    String nome;
    double preco;

    public ProdutoCorrigido(String nome, double preco) {
        this.nome = nome;
        this.preco = preco;
    }

    public String getNome() { return nome; }

    public static void main(String[] args) {
        ProdutoCorrigido p = new ProdutoCorrigido("Notebook Debug", 3000);
        System.out.println("Sucesso! Objeto criado: " + p.getNome() + " - " + p.preco);
    }
}""",

    "Hora.java": """public class Hora {
    int h, m, s;
    public static void main(String[] args) {
        if (args.length < 3) return;
        Hora t = new Hora();
        t.h = Integer.parseInt(args[0]);
        t.m = Integer.parseInt(args[1]);
        t.s = Integer.parseInt(args[2]);
        System.out.printf("Horário Formatado: %02d:%02d:%02d\\n", t.h, t.m, t.s);
    }
}""",

    "Termometro.java": """public class Termometro {
    public static void main(String[] args) {
        if (args.length < 1) return;
        double c = Double.parseDouble(args[0]);
        System.out.println("Temp: " + c + "°C");
        System.out.println("Fahrenheit: " + (c * 1.8 + 32));
    }
}""",

    "Estudante.java": """public class Estudante {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String nome = args[0];
        double media = (Double.parseDouble(args[1]) + Double.parseDouble(args[2])) / 2;
        System.out.println("Aluno: " + nome);
        System.out.println("Média Final: " + media);
        System.out.println("Resultado: " + (media >= 6 ? "APROVADO" : "REPROVADO"));
    }
}""",

    "ItemCompra.java": """public class ItemCompra {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String item = args[0];
        int qtd = Integer.parseInt(args[1]);
        double val = Double.parseDouble(args[2]);
        System.out.println("Item: " + item);
        System.out.println("Subtotal: R$ " + (qtd * val));
    }
}""",

    "Ponto2D.java": """public class Ponto2D {
    public static void main(String[] args) {
        if (args.length < 2) return;
        double x = Double.parseDouble(args[0]);
        double y = Double.parseDouble(args[1]);
        double dist = Math.sqrt(Math.pow(x, 2) + Math.pow(y, 2));
        System.out.printf("Ponto (%.1f, %.1f) -> Distância da origem: %.2f\\n", x, y, dist);
    }
}""",

    "Jogo.java": """public class Jogo {
    String nick;
    int pontos = 0;
    int nivel = 1;

    public void ganharPontos(int p) {
        pontos += p;
        if (pontos >= 100) {
            nivel++;
            pontos -= 100;
            System.out.println("LEVEL UP! Nível " + nivel);
        }
    }

    public static void main(String[] args) {
        if (args.length < 2) return;
        Jogo j = new Jogo();
        j.nick = args[0];
        int pts = Integer.parseInt(args[1]);
        
        System.out.println("Jogador: " + j.nick + " (Lvl " + j.nivel + ")");
        System.out.println("Ganhando " + pts + " pontos...");
        j.ganharPontos(pts);
        System.out.println("Status Final: Lvl " + j.nivel + " | XP: " + j.pontos);
    }
}""",

    "Vendedor.java": """public class Vendedor {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String nome = args[0];
        double base = Double.parseDouble(args[1]);
        double vendas = Double.parseDouble(args[2]);
        double total = base + (vendas * 0.10);
        
        System.out.println("Vendedor: " + nome);
        System.out.println("Base: " + base + " | Comissão (10%): " + (vendas*0.1));
        System.out.println("Salário Final: R$ " + total);
    }
}""",

    "Tamagotchi.java": """public class Tamagotchi {
    int fome = 50, felicidade = 50;

    public void interagir(int comida, int brincadeira) {
        fome -= (comida * 10);
        if (fome < 0) fome = 0;
        
        felicidade += (brincadeira * 10);
        if (felicidade > 100) felicidade = 100;
    }

    public String getHumor() {
        if (felicidade > 70) return "Feliz";
        if (felicidade > 30) return "Normal";
        return "Triste";
    }

    public static void main(String[] args) {
        if (args.length < 3) return;
        Tamagotchi t = new Tamagotchi();
        System.out.println("Tamagotchi: " + args[0]);
        
        int c = Integer.parseInt(args[1]);
        int b = Integer.parseInt(args[2]);
        
        t.interagir(c, b);
        System.out.println("Status: Fome " + t.fome + "% | Felicidade " + t.felicidade + "%");
        System.out.println("Humor: " + t.getHumor());
    }
}""",

    "Cofre.java": """public class Cofre {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String dono = args[0];
        double meta = Double.parseDouble(args[1]);
        double dep = Double.parseDouble(args[2]);
        
        System.out.println("Cofrinho de " + dono);
        System.out.println("Meta: " + meta + " | Guardado: " + dep);
        
        if (dep >= meta) System.out.println("Meta atingida! Parabéns!");
        else System.out.println("Falta guardar: R$ " + (meta - dep));
    }
}""",

    "Turma.java": """public class Turma {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String disc = args[0];
        String prof = args[1];
        int qtd = Integer.parseInt(args[2]);
        
        System.out.println("Disciplina: " + disc + " (" + prof + ")");
        System.out.println("Alunos matriculados: " + qtd);
        System.out.println("Capacidade (40): " + (qtd >= 40 ? "LOTADA" : "Vagas disponíveis"));
    }
}"""
}

# ============================================================================
# FRONTEND CONFIG
# ============================================================================
frontend_config = """
const formConfig = {
    "Pessoa": [ {l:"Nome", t:"text"}, {l:"Idade", t:"number"} ],
    "Cachorro": [ {l:"Nome", t:"text"}, {l:"Raça", t:"text"} ],
    "Produto": [ {l:"Nome", t:"text"}, {l:"Preço", t:"number"}, {l:"Quantidade", t:"number"} ],
    "Livro": [ {l:"Título", t:"text"}, {l:"Autor", t:"text"} ],
    "Carro": [ {l:"Modelo", t:"text"}, {l:"Ano", t:"number"}, {l:"Ação (Acelerar/Frear)", t:"text"} ],
    "Circulo": [ {l:"Raio", t:"number"} ],
    "Retangulo": [ {l:"Base", t:"number"}, {l:"Altura", t:"number"} ],
    "Funcionario": [ {l:"Nome", t:"text"}, {l:"Cargo", t:"text"}, {l:"Salário", t:"number"}, {l:"% Aumento", t:"number"} ],
    
    "ContaBancaria": [ {l:"Titular", t:"text"}, {l:"Depósito", t:"number"}, {l:"Saque", t:"number"} ],
    "Aluno": [ {l:"Nome", t:"text"}, {l:"Nota 1", t:"number"}, {l:"Nota 2", t:"number"} ],
    "Temperatura": [ {l:"Celsius", t:"number"} ],
    "Cliente": [ {l:"CPF (apenas números)", t:"text"} ],
    "Estoque": [ {l:"Qtd Atual", t:"number"}, {l:"Mínimo", t:"number"}, {l:"Ajuste (+/-)", t:"number"} ],
    "Data": [ {l:"Dia", t:"number"}, {l:"Mês", t:"number"}, {l:"Ano", t:"number"} ],
    "FuncionarioBeneficios": [ {l:"Salário Base", t:"number"}, {l:"Vale Transp? (true/false)", t:"text"}, {l:"Vale Alim? (true/false)", t:"text"} ],
    
    "Animal": [ {l:"Nome", t:"text"}, {l:"Tipo", t:"text"}, {l:"Anos passados", t:"number"} ],
    "Calculadora": [ {l:"Número A", t:"number"}, {l:"Número B", t:"number"} ],
    "NotaEscolar": [ {l:"Nota Final", t:"number"} ],
    "ContadorSimples": [ {l:"Incrementos", t:"number"}, {l:"Decrementos", t:"number"} ],
    "Lampada": [ {l:"Potência (W)", t:"number"}, {l:"Estado (Ligar/Desligar)", t:"text"} ],
    "QuizTeorico": [ {l:"Questão (26, 27 ou 28)", t:"number"} ],
    "ProdutoCorrigido": [],
    
    "Hora": [ {l:"Hora", t:"number"}, {l:"Minuto", t:"number"}, {l:"Segundo", t:"number"} ],
    "Termometro": [ {l:"Celsius", t:"number"} ],
    "Estudante": [ {l:"Nome", t:"text"}, {l:"Nota 1", t:"number"}, {l:"Nota 2", t:"number"} ],
    "ItemCompra": [ {l:"Produto", t:"text"}, {l:"Qtd", t:"number"}, {l:"Preço Unit.", t:"number"} ],
    "Ponto2D": [ {l:"X", t:"number"}, {l:"Y", t:"number"} ],
    
    "Jogo": [ {l:"Nickname", t:"text"}, {l:"Pontos ganhos", t:"number"} ],
    "Vendedor": [ {l:"Nome", t:"text"}, {l:"Salário Base", t:"number"}, {l:"Vendas Totais", t:"number"} ],
    "Tamagotchi": [ {l:"Nome", t:"text"}, {l:"Qtd Comida", t:"number"}, {l:"Qtd Brincadeira", t:"number"} ],
    "Cofre": [ {l:"Dono", t:"text"}, {l:"Meta", t:"number"}, {l:"Depósito Inicial", t:"number"} ],
    "Turma": [ {l:"Disciplina", t:"text"}, {l:"Professor", t:"text"}, {l:"Qtd Alunos", t:"number"} ]
};
"""

# ============================================================================
# HTML TEMPLATE
# ============================================================================
html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>POO Studio Java</title>
    <style>
        :root {
            --bg-dark: #0d1117;
            --bg-sidebar: #161b22;
            --accent: #58a6ff;
            --accent-hover: #79c0ff;
            --text-main: #c9d1d9;
            --text-header: #f0f6fc;
            --border: #30363d;
            --terminal-bg: #0a0d10;
            --card-bg: #21262d;
            --success: #3fb950;
            --error: #f85149;
            --warning: #d29922;
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            margin: 0;
            display: flex;
            height: 100vh;
            background: var(--bg-dark);
            color: var(--text-main);
            overflow: hidden;
        }
        
        aside {
            width: 280px;
            background: var(--bg-sidebar);
            border-right: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            box-shadow: 2px 0 10px rgba(0, 0, 0, 0.2);
        }
        
        .sidebar-header {
            padding: 18px 20px;
            font-weight: 700;
            color: var(--text-header);
            border-bottom: 1px solid var(--border);
            font-size: 1.1rem;
            background: rgba(88, 166, 255, 0.1);
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .sidebar-header::before {
            content: "J";
            font-size: 1.3rem;
            color: var(--accent);
        }
        
        .menu-scroll {
            overflow-y: auto;
            flex: 1;
            padding: 10px 0;
        }
        
        .category {
            padding: 15px 20px 8px;
            font-size: 0.75rem;
            font-weight: bold;
            text-transform: uppercase;
            color: #8b949e;
            margin-top: 5px;
            letter-spacing: 0.5px;
        }
        
        .nav-btn {
            display: flex;
            width: 100%;
            padding: 10px 20px;
            background: transparent;
            border: none;
            color: var(--text-main);
            text-align: left;
            cursor: pointer;
            font-size: 0.9rem;
            font-family: inherit;
            transition: all 0.2s ease;
            align-items: center;
            gap: 8px;
        }
        
        .nav-btn::before {
            content: ">";
            font-size: 0.8rem;
            color: #484f58;
            transition: all 0.2s ease;
        }
        
        .nav-btn:hover {
            background: rgba(88, 166, 255, 0.1);
            color: var(--accent);
        }
        
        .nav-btn:hover::before {
            color: var(--accent);
        }
        
        .nav-btn.active {
            background: rgba(88, 166, 255, 0.15);
            color: var(--accent);
            border-left: 3px solid var(--accent);
        }
        
        .nav-btn.active::before {
            content: ">>";
            color: var(--accent);
        }
        
        main {
            flex: 1;
            display: flex;
            flex-direction: column;
            padding: 0;
        }
        
        header {
            padding: 15px 25px;
            background: var(--bg-dark);
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        h2 {
            margin: 0;
            font-size: 1.2rem;
            font-weight: 600;
            color: var(--text-header);
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        h2::before {
            content: "J";
            font-size: 1rem;
            color: var(--accent);
        }
        
        .workspace {
            padding: 25px;
            flex: 1;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }
        
        .card {
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        }
        
        .input-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
            gap: 18px;
            margin-bottom: 20px;
        }
        
        .form-group label {
            display: block;
            font-size: 0.85rem;
            margin-bottom: 8px;
            color: var(--accent);
            font-weight: 500;
        }
        
        .form-group input {
            width: 100%;
            background: rgba(1, 4, 9, 0.5);
            border: 1px solid var(--border);
            color: var(--text-main);
            padding: 10px 12px;
            border-radius: 6px;
            font-family: inherit;
            box-sizing: border-box;
            transition: all 0.2s ease;
        }
        
        .form-group input:focus {
            outline: none;
            border-color: var(--accent);
            box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.2);
        }
        
        button.run {
            background: var(--accent);
            color: white;
            border: none;
            padding: 12px 28px;
            border-radius: 6px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 0.95rem;
            box-shadow: 0 2px 8px rgba(88, 166, 255, 0.3);
        }
        
        button.run:hover {
            background: var(--accent-hover);
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(88, 166, 255, 0.4);
        }
        
        button.run:active {
            transform: translateY(0);
        }
        
        .terminal-window {
            background: var(--terminal-bg);
            border: 1px solid var(--border);
            border-radius: 8px;
            flex: 1;
            display: flex;
            flex-direction: column;
            min-height: 200px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
            overflow: hidden;
        }
        
        .term-header {
            background: var(--bg-sidebar);
            padding: 12px 18px;
            font-size: 0.85rem;
            border-bottom: 1px solid var(--border);
            color: #8b949e;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .term-header::before {
            content: ">";
            color: var(--success);
        }
        
        #output {
            padding: 18px;
            font-family: ui-monospace, SFMono-Regular, 'SF Mono', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 0.9rem;
            color: var(--text-main);
            flex: 1;
            overflow-y: auto;
            white-space: pre-wrap;
            line-height: 1.5;
        }
        
        .success {
            color: var(--success);
            font-weight: 600;
        }
        
        .error {
            color: var(--error);
            font-weight: 600;
        }
        
        .warning {
            color: var(--warning);
        }
        
        ::-webkit-scrollbar {
            width: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: var(--bg-sidebar);
        }
        
        ::-webkit-scrollbar-thumb {
            background: var(--border);
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: #484f58;
        }
        
        .status {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 0.85rem;
            color: #8b949e;
        }
        
        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: var(--success);
        }
        
        .status-dot.offline {
            background: var(--error);
        }
        
        .empty-state {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 100%;
            color: #8b949e;
            text-align: center;
            padding: 40px;
        }
        
        .empty-state-icon {
            font-size: 3rem;
            margin-bottom: 20px;
            opacity: 0.5;
        }
        
        .empty-state h3 {
            font-size: 1.2rem;
            margin-bottom: 10px;
            color: var(--text-main);
        }
    </style>
</head>
<body>

<aside>
    <div class="sidebar-header">JAVA POO STUDIO</div>
    <div class="menu-scroll" id="menu"></div>
</aside>

<main>
    <header>
        <h2 id="class-title">Selecione um arquivo</h2>
        <div class="status">
            <div class="status-dot" id="status-dot"></div>
            <span id="status-text">Conectado</span>
        </div>
    </header>

    <div class="workspace">
        <div class="card" id="input-card" style="display:none">
            <div class="input-grid" id="inputs"></div>
            <button class="run" onclick="runCode()">
                <span>></span> Executar Classe
            </button>
        </div>

        <div id="empty-state" class="empty-state">
            <div class="empty-state-icon">J</div>
            <h3>POO Studio Java</h3>
            <p>Selecione uma classe Java no menu lateral para começar</p>
        </div>

        <div class="terminal-window">
            <div class="term-header">TERMINAL</div>
            <div id="output">// Sistema inicializado. Pronto para executar classes Java.</div>
        </div>
    </div>
</main>

<script>
    const formConfig = {
        "Pessoa": [ {l:"Nome", t:"text"}, {l:"Idade", t:"number"} ],
        "Cachorro": [ {l:"Nome", t:"text"}, {l:"Raça", t:"text"} ],
        "Produto": [ {l:"Nome", t:"text"}, {l:"Preço", t:"number"}, {l:"Quantidade", t:"number"} ],
        "Livro": [ {l:"Título", t:"text"}, {l:"Autor", t:"text"} ],
        "Carro": [ {l:"Modelo", t:"text"}, {l:"Ano", t:"number"}, {l:"Ação (Acelerar/Frear)", t:"text"} ],
        "Circulo": [ {l:"Raio", t:"number"} ],
        "Retangulo": [ {l:"Base", t:"number"}, {l:"Altura", t:"number"} ],
        "Funcionario": [ {l:"Nome", t:"text"}, {l:"Cargo", t:"text"}, {l:"Salário", t:"number"}, {l:"% Aumento", t:"number"} ],
        
        "ContaBancaria": [ {l:"Titular", t:"text"}, {l:"Depósito", t:"number"}, {l:"Saque", t:"number"} ],
        "Aluno": [ {l:"Nome", t:"text"}, {l:"Nota 1", t:"number"}, {l:"Nota 2", t:"number"} ],
        "Temperatura": [ {l:"Celsius", t:"number"} ],
        "Cliente": [ {l:"CPF (apenas números)", t:"text"} ],
        "Estoque": [ {l:"Qtd Atual", t:"number"}, {l:"Mínimo", t:"number"}, {l:"Ajuste (+/-)", t:"number"} ],
        "Data": [ {l:"Dia", t:"number"}, {l:"Mês", t:"number"}, {l:"Ano", t:"number"} ],
        "FuncionarioBeneficios": [ {l:"Salário Base", t:"number"}, {l:"Vale Transp? (true/false)", t:"text"}, {l:"Vale Alim? (true/false)", t:"text"} ],
        
        "Animal": [ {l:"Nome", t:"text"}, {l:"Tipo", t:"text"}, {l:"Anos passados", t:"number"} ],
        "Calculadora": [ {l:"Número A", t:"number"}, {l:"Número B", t:"number"} ],
        "NotaEscolar": [ {l:"Nota Final", t:"number"} ],
        "ContadorSimples": [ {l:"Incrementos", t:"number"}, {l:"Decrementos", t:"number"} ],
        "Lampada": [ {l:"Potência (W)", t:"number"}, {l:"Estado (Ligar/Desligar)", t:"text"} ],
        "QuizTeorico": [ {l:"Questão (26, 27 ou 28)", t:"number"} ],
        "ProdutoCorrigido": [],
        
        "Hora": [ {l:"Hora", t:"number"}, {l:"Minuto", t:"number"}, {l:"Segundo", t:"number"} ],
        "Termometro": [ {l:"Celsius", t:"number"} ],
        "Estudante": [ {l:"Nome", t:"text"}, {l:"Nota 1", t:"number"}, {l:"Nota 2", t:"number"} ],
        "ItemCompra": [ {l:"Produto", t:"text"}, {l:"Qtd", t:"number"}, {l:"Preço Unit.", t:"number"} ],
        "Ponto2D": [ {l:"X", t:"number"}, {l:"Y", t:"number"} ],
        
        "Jogo": [ {l:"Nickname", t:"text"}, {l:"Pontos ganhos", t:"number"} ],
        "Vendedor": [ {l:"Nome", t:"text"}, {l:"Salário Base", t:"number"}, {l:"Vendas Totais", t:"number"} ],
        "Tamagotchi": [ {l:"Nome", t:"text"}, {l:"Qtd Comida", t:"number"}, {l:"Qtd Brincadeira", t:"number"} ],
        "Cofre": [ {l:"Dono", t:"text"}, {l:"Meta", t:"number"}, {l:"Depósito Inicial", t:"number"} ],
        "Turma": [ {l:"Disciplina", t:"text"}, {l:"Professor", t:"text"}, {l:"Qtd Alunos", t:"number"} ]
    };

    const menuData = [
        { cat: "Básico", files: ["Pessoa", "Cachorro", "Produto", "Livro", "Carro", "Circulo", "Retangulo", "Funcionario"] },
        { cat: "Intermediário", files: ["ContaBancaria", "Aluno", "Temperatura", "Cliente", "Estoque", "Data", "FuncionarioBeneficios"] },
        { cat: "Avançado", files: ["Animal", "Calculadora", "NotaEscolar", "ContadorSimples", "Lampada", "QuizTeorico", "ProdutoCorrigido"] },
        { cat: "Integrado", files: ["Hora", "Termometro", "Estudante", "ItemCompra", "Ponto2D"] },
        { cat: "Desafios", files: ["Jogo", "Vendedor", "Tamagotchi", "Cofre", "Turma"] }
    ];

    const menuEl = document.getElementById('menu');
    const emptyStateEl = document.getElementById('empty-state');
    let activeClass = "";

    menuData.forEach(group => {
        const cat = document.createElement('div');
        cat.className = 'category';
        cat.innerText = group.cat;
        menuEl.appendChild(cat);
        
        group.files.forEach(f => {
            const btn = document.createElement('button');
            btn.className = 'nav-btn';
            btn.innerText = f + ".java";
            btn.onclick = () => selectClass(f, btn);
            menuEl.appendChild(btn);
        });
    });

    function selectClass(cls, btn) {
        activeClass = cls;
        document.getElementById('class-title').innerText = cls + ".java";
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        
        const inputsDiv = document.getElementById('inputs');
        const card = document.getElementById('input-card');
        inputsDiv.innerHTML = "";
        card.style.display = 'block';
        emptyStateEl.style.display = 'none';
        
        const fields = formConfig[cls] || [];
        if(fields.length === 0) {
            inputsDiv.innerHTML = "<div style='color:#8b949e; font-size:0.9rem; padding:10px;'>Esta classe executa sem parâmetros externos.</div>";
        } else {
            fields.forEach((field, idx) => {
                inputsDiv.innerHTML += `
                    <div class="form-group">
                        <label>${field.l}</label>
                        <input type="${field.t}" id="arg${idx}" placeholder="Digite o valor...">
                    </div>`;
            });
        }
        document.getElementById('output').innerText = "// Pronto para compilar e executar " + cls + ".java";
    }

    async function runCode() {
        const out = document.getElementById('output');
        const statusDot = document.getElementById('status-dot');
        const statusText = document.getElementById('status-text');
        
        out.innerText = "> Compilando " + activeClass + ".java...";
        statusDot.classList.add('offline');
        statusText.textContent = "Executando...";
        
        const inputs = document.getElementById('inputs').querySelectorAll('input');
        let args = [];
        inputs.forEach(i => args.push(i.value));
        
        try {
            const resp = await fetch(`/run?file=${activeClass}&args=${encodeURIComponent(args.join(","))}`);
            const data = await resp.json();
            
            if(data.success) {
                out.innerHTML = "<span class='success'>BUILD SUCCESS</span>\\n\\n" + data.output;
            } else {
                out.innerHTML = "<span class='error'>BUILD FAILED</span>\\n\\n" + data.error;
            }
            
            statusDot.classList.remove('offline');
            statusText.textContent = "Conectado";
        } catch(e) {
            out.innerHTML = "<span class='error'>Erro de conexão com o servidor local.</span>";
            statusDot.classList.add('offline');
            statusText.textContent = "Desconectado";
        }
    }

    document.getElementById('status-dot').classList.remove('offline');
</script>
</body>
</html>"""

# ============================================================================
# SERVIDOR LOCAL
# ============================================================================
class JavaBridge(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/run'):
            try:
                query = parse_qs(urlparse(self.path).query)
                fname = query.get('file', [''])[0]
                args_raw = query.get('args', [''])[0]
                java_args = args_raw.split(",") if args_raw else []

                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()

                src_file = os.path.join(SRC_DIR, fname + ".java")
                
                print(f"Compilando: {src_file}")
                
                compile_cmd = ["javac", "-encoding", "UTF-8", src_file]
                result = subprocess.run(compile_cmd, capture_output=True, text=True, timeout=10)
                
                if result.returncode != 0:
                    resp = {"success": False, "error": result.stderr}
                    self.wfile.write(json.dumps(resp).encode('utf-8'))
                    return

                print(f"Executando: {fname} com args: {java_args}")
                run_cmd = ["java", "-Dfile.encoding=UTF-8", "-cp", SRC_DIR, fname] + java_args
                result = subprocess.run(run_cmd, capture_output=True, text=True, timeout=10)
                
                if result.returncode == 0:
                    resp = {"success": True, "output": result.stdout}
                else:
                    resp = {"success": False, "error": result.stderr}
                    
            except subprocess.TimeoutExpired:
                resp = {"success": False, "error": "Timeout: processo excedeu o tempo limite"}
            except Exception as e:
                resp = {"success": False, "error": f"Erro no servidor: {str(e)}"}
                
            self.wfile.write(json.dumps(resp).encode('utf-8'))
        else:
            super().do_GET()

# ============================================================================
# MAIN
# ============================================================================
def main():
    if not os.path.exists(PROJECT_NAME):
        os.makedirs(PROJECT_NAME)
    
    project_src_dir = os.path.join(PROJECT_NAME, SRC_DIR)
    if not os.path.exists(project_src_dir):
        os.makedirs(project_src_dir)

    print(f"Gerando {len(java_sources)} classes Java...")
    for filename, code in java_sources.items():
        path = os.path.join(project_src_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(code)
        print(f"  {filename}")

    index_path = os.path.join(PROJECT_NAME, "index.html")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(html_template)
    print(f"  index.html")

    try:
        current_script_path = os.path.abspath(sys.argv[0])
        destination_path = os.path.join(PROJECT_NAME, os.path.basename(current_script_path))
        shutil.copy2(current_script_path, destination_path)
        print(f"Script copiado para: {destination_path}")
    except Exception as e:
        print(f"Aviso: Não foi possível copiar o script: {e}")

    os.chdir(PROJECT_NAME)
    print(f"Projeto '{PROJECT_NAME}' montado com sucesso!")
    print(f"Diretório: {os.getcwd()}")
    print(f"Servidor rodando em: http://localhost:{SERVER_PORT}")
    print("   (Pressione Ctrl+C para encerrar)")

    try:
        with socketserver.TCPServer(("", SERVER_PORT), JavaBridge) as server:
            print(f"Servindo a partir de: {os.getcwd()}")
            server.serve_forever()
    except KeyboardInterrupt:
        print("Servidor encerrado.")
    except Exception as e:
        print(f"Erro ao iniciar servidor: {e}")

if __name__ == "__main__":
    main()
