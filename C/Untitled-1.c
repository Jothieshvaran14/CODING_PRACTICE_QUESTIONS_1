#include <stdio.h>

int main() {
  int matrix[3][3] = {{345, 2, 3}, {4, 5, 6}, {7, 8, 9}};
  int transpose[3][3];

  // Add the matrix
  for (int i = 0; i < 3; i++) {
    for (int j = 0; j < 3; j++) {
      transpose[i][j] = matrix[i][j] + matrix[j][i];
    }
  }

  // Transpose the matrix
  for (int i = 0; i < 3; i++) {
    for (int j = 0; j < i; j++) {
      int temp = transpose[i][j];
      transpose[i][j] = transpose[j][i];
      transpose[j][i] = temp;
    }
  }

  // Print the transpose matrix
  for (int i = 0; i < 3; i++) {
    for (int j = 0; j < 3; j++) {
      printf("%d ", transpose[i][j]);
    }
    printf("\n");
  }

}