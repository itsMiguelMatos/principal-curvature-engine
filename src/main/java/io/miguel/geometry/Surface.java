package io.miguel.geometry;
/** A C2 parametric immersion; derivatives are with respect to u and v. */
@FunctionalInterface public interface Surface {
    record Jet(Vec3 p, Vec3 u, Vec3 v, Vec3 uu, Vec3 uv, Vec3 vv) {}
    Jet at(double u,double v);
    @FunctionalInterface interface Position { Vec3 at(double u,double v); }
    /** Central differences; caller supplies an interior point and suitable step. */
    static Surface numerical(Position f,double h){
        if(!Double.isFinite(h)||h<=0)throw new IllegalArgumentException("Positive finite step required");
        return (u,v)->{
            Vec3 p=f.at(u,v),a=f.at(u+h,v),b=f.at(u-h,v),c=f.at(u,v+h),d=f.at(u,v-h);
            Vec3 mixed=f.at(u+h,v+h).sub(f.at(u+h,v-h)).sub(f.at(u-h,v+h)).add(f.at(u-h,v-h));
            return new Jet(p,a.sub(b).scale(1/(2*h)),c.sub(d).scale(1/(2*h)),a.sub(p.scale(2)).add(b).scale(1/(h*h)),mixed.scale(1/(4*h*h)),c.sub(p.scale(2)).add(d).scale(1/(h*h)));
        };
    }
}
