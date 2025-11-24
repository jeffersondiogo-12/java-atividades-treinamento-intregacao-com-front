public class Lampada {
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
}