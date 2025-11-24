public class NotaEscolar {
    public static void main(String[] args) {
        if (args.length < 1) return;
        double n = Double.parseDouble(args[0]);
        String c = "Insuficiente";
        
        if (n >= 9) c = "Excelente";
        else if (n >= 7) c = "Bom";
        else if (n >= 5) c = "Regular";

        System.out.println("Nota: " + n + " -> Conceito: " + c);
    }
}