import java.util.Scanner;

public class Assignment1 {

    // Recursive function
    static int fibRecursive(int n) {
        if (n <= 1)
            return n;
        else
            return fibRecursive(n - 1) + fibRecursive(n - 2);
    }

    // Iterative function
    static void fibIterative(int n) {
        int a = 0, b = 1;
        System.out.print("Fibonacci Sequence (Iterative): ");
        for (int i = 0; i < n; i++) {
            System.out.print(a + " ");
            int next = a + b;
            a = b;
            b = next;
        }
        System.out.println();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of terms: ");
        int n = sc.nextInt();

        // Iterative
        fibIterative(n);

        // Recursive
        System.out.print("Fibonacci Sequence (Recursive): ");
        for (int i = 0; i < n; i++) {
            System.out.print(fibRecursive(i) + " ");
        }
        sc.close();
    }
}
