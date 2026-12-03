#include <stdio.h>
struct ListNode {
     int val;
     struct ListNode *next;
};

struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2) {
  struct ListNode* res = NULL;
  if(list2 == NULL){
    res = list1;
  }else if(list1 == NULL){
    res = list2;
  }else if(list1->val < list2->val){
    res = list1;
    res->next = mergeTwoLists(list1->next, list2);
  }else{
    res = list2;
    res->next = mergeTwoLists(list1, list2->next);
  }
  return res;
}
