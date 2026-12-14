import io.miguel.geometry.*;
import java.util.Locale;

// Run with: java -cp dist/app.jar docs/UsageStudy.java
public class UsageStudy {
    public static void main(String[] args) {
        Locale.setDefault(Locale.ROOT);
        Surface skew = (u,v) -> {
            double x=u+2*v, y=3*v;
            return new Surface.Jet(new Vec3(x,y,(x*x-y*y)/2),
                new Vec3(1,0,x), new Vec3(2,3,2*x-3*y),
                new Vec3(0,0,1), new Vec3(0,0,2), new Vec3(0,0,-5));
        };
        var j=skew.at(0,0);
        var r=Curvature.evaluate(j);
        System.out.printf("UV dot: %.6f%n",j.u().dot(j.v()));
        System.out.printf("Raw second-form eigenvalues: %.6f, %.6f%n",-2+Math.sqrt(13),-2-Math.sqrt(13));
        System.out.printf("Principal values: %.6f, %.6f%n",r.k1(),r.k2());
        System.out.printf("Principal axes dot: %.3g%n",r.d1().dot(r.d2()));
        for(int a:new int[]{0,30,45,60,90})
            System.out.printf("Direction %2d deg: %+.6f%n",a,r.normalCurvature(Math.toRadians(a)));
        var torus=Surfaces.named("torus").surface();
        for(double v:new double[]{0,Math.PI/2,Math.PI}) {
            var t=Curvature.evaluate(torus.at(0,v));
            System.out.printf("Torus v=%8.5f: k1=%+.6f k2=%+.6f K=%+.6f %s%n",v,t.k1(),t.k2(),t.gaussian(),t.type());
        }
        // A small but nonzero curvature is not necessarily classified FLAT.
        var tiny=Curvature.evaluate(new Surface.Jet(new Vec3(0,0,0),new Vec3(1,0,0),new Vec3(0,1,0),new Vec3(0,0,1e-12),new Vec3(0,0,0),new Vec3(0,0,1e-12)));
        System.out.printf("Small curvature: k1=%.3g k2=%.3g %s%n",tiny.k1(),tiny.k2(),tiny.type());
    }
}
