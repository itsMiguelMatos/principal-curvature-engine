package io.miguel.geometry;
/** Immutable Euclidean vector. All inputs must be finite. */
public record Vec3(double x, double y, double z) {
    public Vec3 { if (!Double.isFinite(x)||!Double.isFinite(y)||!Double.isFinite(z)) throw new IllegalArgumentException("Non-finite vector"); }
    public Vec3 add(Vec3 v){return new Vec3(x+v.x,y+v.y,z+v.z);}
    public Vec3 sub(Vec3 v){return add(v.scale(-1));}
    public Vec3 scale(double k){return new Vec3(x*k,y*k,z*k);}
    public double dot(Vec3 v){return x*v.x+y*v.y+z*v.z;}
    public Vec3 cross(Vec3 v){return new Vec3(y*v.z-z*v.y,z*v.x-x*v.z,x*v.y-y*v.x);}
    public double norm(){return Math.hypot(Math.hypot(x,y),z);}
    public Vec3 unit(){double n=norm();if(!(n>0))throw new IllegalArgumentException("Zero vector");return scale(1/n);}
    public String csv(){return x+","+y+","+z;}
    public String obj(){return x+" "+y+" "+z;}
}
