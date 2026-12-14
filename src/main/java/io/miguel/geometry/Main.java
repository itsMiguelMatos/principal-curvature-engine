package io.miguel.geometry;
import java.io.*;import java.nio.file.*;
public final class Main {
    public static void main(String[] args)throws IOException{
        if(args.length!=3){System.out.println("Usage: java -jar dist/app.jar SURFACE GRID OUTPUT_DIRECTORY");return;}
        var d=Surfaces.named(args[0]);int n=Integer.parseInt(args[1]);if(n<3||n>500)throw new IllegalArgumentException("Grid 3..500");
        Path out=Path.of(args[2]);Files.createDirectories(out);
        Path csv=out.resolve("curvature.csv"),obj=out.resolve("surface.obj");if(Files.exists(csv)||Files.exists(obj))throw new IOException("Output already exists; choose a new directory");
        double min=Double.POSITIVE_INFINITY,max=Double.NEGATIVE_INFINITY,orth=0;
        try(var w=Files.newBufferedWriter(csv,StandardOpenOption.CREATE_NEW);var m=Files.newBufferedWriter(obj,StandardOpenOption.CREATE_NEW)){
            w.write("u,v,x,y,z,nx,ny,nz,d1x,d1y,d1z,d2x,d2y,d2z,k1,k2,K,H,umbilic,type\n");m.write("# Parameter grid: open boundaries, duplicate periodic seam vertices\n");
            for(int i=0;i<n;i++)for(int k=0;k<n;k++){
                double u=d.u0()+(d.u1()-d.u0())*i/(n-1),v=d.v0()+(d.v1()-d.v0())*k/(n-1);var r=Curvature.evaluate(d.surface().at(u,v));
                w.write(u+","+v+","+r.point().csv()+","+r.normal().csv()+","+r.d1().csv()+","+r.d2().csv()+","+r.k1()+","+r.k2()+","+r.gaussian()+","+r.mean()+","+r.umbilic()+","+r.type()+"\n");
                m.write("v "+r.point().obj()+"\n");min=Math.min(min,r.gaussian());max=Math.max(max,r.gaussian());orth=Math.max(orth,Math.max(Math.abs(r.d1().dot(r.d2())),Math.max(Math.abs(r.d1().dot(r.normal())),Math.abs(r.d2().dot(r.normal())))));
            }
            for(int i=0;i<n-1;i++)for(int k=0;k<n-1;k++){int a=i*n+k+1,b=a+n,c=b+1,e=a+1;m.write("f "+a+" "+b+" "+c+"\nf "+a+" "+c+" "+e+"\n");}
        }
        System.out.printf(java.util.Locale.ROOT,"samples=%d K_min=%.10g K_max=%.10g max_abs_dot=%.3g%n",n*n,min,max,orth);
    }
}
