public class Reverse {
    /*
     * s1 = "this . that , there"
     * output: "there , that . this"
     * 
     * 
    //  * \ 
     */

     public static String reverseString(String s){

        try {

            String result = "";
            int r_index = s.length() - 1; // length of the string 
            int l_index = 0;
            int temp_index = s.length();

            while (l_index <= r_index){
                if (s.charAt(r_index) == ' '){
                    result += s.substring(r_index + 1 ,temp_index); // add the end
                    result += " ";
                    temp_index = r_index; // not too sure
                }
                r_index -= 1;
            }
            result += s.substring(0,temp_index);
            return result;
            
        } catch (Exception e) {
            return e.getMessage();
        }

     }

     public static void main(String[] args) {
        String s = null;
        String output = "";
        String result = reverseString(s);
        System.out.println(result);
        

        System.out.println(result.equals(output));
     }
}
