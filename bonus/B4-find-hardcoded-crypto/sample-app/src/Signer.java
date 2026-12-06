// Signs audit records. (Lab B4 sample: deliberately quantum-vulnerable.)
import java.security.KeyPairGenerator;
import java.security.Signature;
import java.security.spec.ECGenParameterSpec;

public class Signer {
    public static void main(String[] args) throws Exception {
        // Finding: EC key pair on secp256r1 (P-256)
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("EC");
        kpg.initialize(new ECGenParameterSpec("secp256r1"));
        // Finding: SHA256withECDSA signature
        Signature sig = Signature.getInstance("SHA256withECDSA");
        // Finding: RSA key pair, 2048 bits
        KeyPairGenerator rsa = KeyPairGenerator.getInstance("RSA");
        rsa.initialize(2048);
    }
}
