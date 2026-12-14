import io.miguel.geometry.*;
public class GeometryStudy {
 public static void main(String[] args){
 var s=Surfaces.named("sphere").surface(); var exact=Curvature.evaluate(s.at(.4,.3));
 System.out.println("step,k1,k2,max_error");
 for(double h:new double[]{.1,.03,.01,.003,.001,.0003,.0001,.00003,.00001,.000003,.000001,.0000003,.0000001}){
 var j=Surface.numerical((u,v)->s.at(u,v).p(),h).at(.4,.3);var k=Curvature.evaluate(j);System.out.printf(java.util.Locale.ROOT,"%.12g,%.12g,%.12g,%.12g%n",h,k.k1(),k.k2(),Math.max(Math.abs(k.k1()-exact.k1()),Math.abs(k.k2()-exact.k2())));}
 var p=Surface.numerical((u,v)->new Vec3(u+2*v,3*v,((u+2*v)*(u+2*v)-9*v*v)/2),.001);var j=p.at(0,0);var c=Curvature.evaluate(j);System.err.println("oblique: "+c+" raw L,M,N: "+c.normal().dot(j.uu())+","+c.normal().dot(j.uv())+","+c.normal().dot(j.vv()));
 }
}
