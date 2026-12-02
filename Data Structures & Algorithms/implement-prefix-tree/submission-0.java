class Node{
    boolean isEnd;
    Map<Character,Node> child;
    Node(){
        isEnd=false;
        child=new HashMap<>();
    }
}
class PrefixTree {

private final Node root;
    public PrefixTree() {
         this.root=new Node();
    }

    public void insert(String word) {
        Node node=root;
        for(var ch:word.toCharArray()){
            if(!node.child.containsKey(ch)){
                node.child.put(ch,new Node());
            }
            node=node.child.get(ch);
        }
        node.isEnd=true;

    }

    public boolean search(String word) {
        Node node=root;
        for(var ch:word.toCharArray()){
            node=node.child.get(ch);
            if(node==null) return false;
        }
        if(node!=null && node.isEnd==true)return true; return false;

    }

    public boolean startsWith(String prefix) {
Node node=root;
        for(var ch:prefix.toCharArray()){
            node=node.child.get(ch);
            if(node==null) return false;
        }
        return true;
    }
}
