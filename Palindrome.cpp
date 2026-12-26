#include <iostream>
using namespace std;
int main() {
    int n, original, reversed = 0, remainder;
    cout << "Enter a positive integer: ";
    cin >> n;
    original = n; 
    if (n < 0) {
        cout << n << " is not a palindrome." << endl;
        return 0;
    }
    while (n != 0) {
        remainder = n % 10;
        reversed = reversed * 10 + remainder;
        n /= 10;
    }
    if (original == reversed) {
        cout << original << " is a palindrome." << endl;
    } else {
        cout << original << " is not a palindrome." << endl;
    }
    return 0;
}
