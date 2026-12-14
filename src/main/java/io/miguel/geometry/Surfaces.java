package io.miguel.geometry;
public final class Surfaces {
    private Surfaces(){}
    public record Domain(Surface surface,double u0,double u1,double v0,double v1){}
    public static Domain named(String name){return switch(name){
        case "plane" -> new Domain((u,v)->new Surface.Jet(new Vec3(u,v,0),new Vec3(1,0,0),new Vec3(0,1,0),new Vec3(0,0,0),new Vec3(0,0,0),new Vec3(0,0,0)),-2,2,-2,2);
        case "saddle" -> new Domain((u,v)->new Surface.Jet(new Vec3(u,v,(u*u-v*v)/2),new Vec3(1,0,u),new Vec3(0,1,-v),new Vec3(0,0,1),new Vec3(0,0,0),new Vec3(0,0,-1)),-2,2,-2,2);
        case "sphere" -> new Domain((u,v)->{double C=Math.cos(u),S=Math.sin(u),c=Math.cos(v),s=Math.sin(v);return new Surface.Jet(new Vec3(2*C*c,2*S*c,2*s),new Vec3(-2*S*c,2*C*c,0),new Vec3(-2*C*s,-2*S*s,2*c),new Vec3(-2*C*c,-2*S*c,0),new Vec3(2*S*s,-2*C*s,0),new Vec3(-2*C*c,-2*S*c,-2*s));},0,2*Math.PI,-Math.PI/2+.04,Math.PI/2-.04);
        case "cylinder" -> new Domain((u,v)->{double c=Math.cos(u),s=Math.sin(u);return new Surface.Jet(new Vec3(2*c,2*s,v),new Vec3(-2*s,2*c,0),new Vec3(0,0,1),new Vec3(-2*c,-2*s,0),new Vec3(0,0,0),new Vec3(0,0,0));},0,2*Math.PI,-2,2);
        case "torus" -> new Domain((u,v)->{double C=Math.cos(u),S=Math.sin(u),c=Math.cos(v),s=Math.sin(v),r=3+c;return new Surface.Jet(new Vec3(r*C,r*S,s),new Vec3(-r*S,r*C,0),new Vec3(-s*C,-s*S,c),new Vec3(-r*C,-r*S,0),new Vec3(s*S,-s*C,0),new Vec3(-c*C,-c*S,-s));},0,2*Math.PI,0,2*Math.PI);
        default -> throw new IllegalArgumentException("Use plane, saddle, sphere, cylinder or torus");};}
}
