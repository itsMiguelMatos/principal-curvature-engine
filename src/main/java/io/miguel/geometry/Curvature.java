package io.miguel.geometry;
/** Shape operator expressed in an orthonormal tangent basis (not raw UV coordinates). */
public final class Curvature {
    private Curvature(){}
    public record Result(Vec3 point,Vec3 normal,Vec3 d1,Vec3 d2,double k1,double k2,boolean umbilic){
        public double gaussian(){return k1*k2;}
        public double mean(){return (k1+k2)/2;}
        public double normalCurvature(double theta){double c=Math.cos(theta),s=Math.sin(theta);return k1*c*c+k2*s*s;}
        public String type(){double t=1e-9*Math.max(Math.abs(k1),Math.abs(k2));boolean a=Math.abs(k1)<=t,b=Math.abs(k2)<=t;return a&&b?"FLAT":a||b?"PARABOLIC":Math.signum(k1)==Math.signum(k2)?"ELLIPTIC":"HYPERBOLIC";}
    }
    public static Result evaluate(Surface.Jet j){
        double a=j.u().norm(),vlen=j.v().norm();
        if(!(a>0&&vlen>0))throw new IllegalArgumentException("Singular parameterization");
        Vec3 e=j.u().unit();double b=e.dot(j.v());Vec3 perp=j.v().sub(e.scale(b));double c=perp.norm();
        if(c/vlen<1e-10)throw new IllegalArgumentException("Near-collinear tangent vectors");
        Vec3 f=perp.unit(),normal=e.cross(f).unit(); f=normal.cross(e).unit();
        // J = [e f] R, R = [[a,b],[0,c]]. A = R^-T II R^-1.
        double L=normal.dot(j.uu()),M=normal.dot(j.uv()),N=normal.dot(j.vv());
        double q=-b/a;
        double x=L/a/a,y=(M+q*L)/a/c,z=(N+2*q*M+q*q*L)/c/c;
        double mid=x/2+z/2,rad=Math.hypot(x/2-z/2,y),hi=mid+rad,lo=mid-rad;
        if(!Double.isFinite(hi)||!Double.isFinite(lo))throw new IllegalArgumentException("Unrepresentable curvature");
        double theta=.5*Math.atan2(y,x/2-z/2);
        Vec3 d1=e.scale(Math.cos(theta)).add(f.scale(Math.sin(theta))).unit(),d2=normal.cross(d1).unit();
        return new Result(j.p(),normal,d1,d2,hi,lo,rad<=1e-9*Math.max(Math.abs(hi),Math.abs(lo)));
    }
}
