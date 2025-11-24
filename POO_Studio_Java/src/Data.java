public class Data {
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
}