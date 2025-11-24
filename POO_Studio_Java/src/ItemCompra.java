public class ItemCompra {
    public static void main(String[] args) {
        if (args.length < 3) return;
        String item = args[0];
        int qtd = Integer.parseInt(args[1]);
        double val = Double.parseDouble(args[2]);
        System.out.println("Item: " + item);
        System.out.println("Subtotal: R$ " + (qtd * val));
    }
}