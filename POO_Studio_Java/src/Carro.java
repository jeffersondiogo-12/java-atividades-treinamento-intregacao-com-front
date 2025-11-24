public class Carro {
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
}