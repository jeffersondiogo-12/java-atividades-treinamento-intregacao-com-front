public class Estoque {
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
}