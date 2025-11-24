public class ContadorSimples {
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
}