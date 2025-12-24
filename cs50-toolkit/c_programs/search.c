#include <stdio.h>

// Linear Search: O(n)
int linear_search(int arr[], int size, int target)
{
    for (int i = 0; i < size; i++)
    {
        if (arr[i] == target)
        {
            return i;
        }
    }
    return -1;
}

// Binary Search: O(log n)
// Array must be sorted
int binary_search(int arr[], int size, int target)
{
    int left = 0;
    int right = size - 1;

    while (left <= right)
    {
        int mid = (left + right) / 2;

        if (arr[mid] == target)
        {
            return mid;
        }
        else if (arr[mid] < target)
        {
            left = mid + 1;
        }
        else
        {
            right = mid - 1;
        }
    }
    return -1;
}

int main(void)
{
    int numbers[] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
    int size = sizeof(numbers) / sizeof(numbers[0]);
    int target = 23;

    int index_linear = linear_search(numbers, size, target);
    int index_binary = binary_search(numbers, size, target);

    printf("Linear Search index: %i\n", index_linear);
    printf("Binary Search index: %i\n", index_binary);

    return 0;
}
