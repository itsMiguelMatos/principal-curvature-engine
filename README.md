# Principal Curvature Engine

Java 17 · Parametric surfaces · Local surface analysis

A point on a 3D surface has a tangent plane, but that plane does not tell us how the surface bends. This library takes the first and second derivatives of a parametric patch and returns two perpendicular directions in that plane, together with the signed curvature along each one.

The distinction matters when inspecting a surface before placing a feature on it. A cylinder is curved around its circumference and straight along its axis. A sphere bends equally in every direction. A saddle bends in opposite senses along two axes. A single scalar or a surface normal cannot distinguish all three cases.

The library provides the measurements for such decisions; it does not place features, reconstruct scanned objects or modify Blender meshes.

<table>
<tr><th align="left">Input</th><th align="left">Result</th></tr>
<tr><td>Surface.Jet: point, two tangent vectors and three second derivatives</td><td>Curvature.Result: normal, two principal axes, two signed curvatures, Gaussian and mean curvature</td></tr>
<tr><td>Parametric grid supplied by the CLI</td><td>CSV field for inspection and OBJ geometry for a viewer</td></tr>
</table>

## Try the saddle first

```sh
java -jar dist/app.jar saddle 41 out/saddle
```

Open `out/saddle/surface.obj` in Blender and inspect `out/saddle/curvature.csv`. The grid contains 1,681 vertices and 3,200 triangular faces. At the origin, the CSV gives principal values +1 and −1. The same row gives the two spatial directions responsible for those values.

![Saddle axes and directional curvature computed from the exported grid](docs/plate-01-saddle.svg)

The highlighted sections bend in opposite senses. The graph is calculated from the principal values in the center row of the [actual CSV](examples/saddle/curvature.csv). Perpendicularity is a property of the 3D vectors, not of their angles in a perspective drawing.

Other included inputs: `plane`, `sphere`, `cylinder`, `torus`. The second argument is the number of samples per parameter axis (3 to 500), not a world-space distance. Use a new output directory for each run.

## What goes wrong with the obvious implementation?

The parameter axes of a surface are not necessarily perpendicular, nor are they necessarily unit length. For example, a CAD patch could describe the same saddle with x = u + 2v and y = 3v. At its center the two tangent vectors are (1, 0, 0) and (2, 3, 0).

Their dot product is 2. Treating them as Cartesian axes would give a curvature that depends on the parameterization rather than the surface itself.

![Comparison of the actual input and computed principal axes](docs/implementation-detail.svg)

<table>
<tr><th align="left">01 · The metric of the tangent plane</th></tr>
<tr><td>
<pre>J  = [ Xu  Xv ]
I  = [ Xu·Xu  Xu·Xv ]
     [ Xv·Xu  Xv·Xv ]

I at the skewed saddle:
     [ 1   2 ]
     [ 2  13 ]</pre>
The first fundamental form I accounts for the actual lengths and angles of parameter displacements. For a parameter direction w, its physical tangent is Jw and its squared length is wᵀIw. This is why dividing by parameter length alone would be wrong.
</td></tr>
<tr><th align="left">02 · Measure bending in the normal direction</th></tr>
<tr><td>
<pre>n = unit(Xu × Xv)
L = n · Xuu
M = n · Xuv
N = n · Xvv

II = [ L  M ] = [ 1   2 ]
     [ M  N ]   [ 2  −5 ]</pre>
The second derivatives contain changes in both speed and direction. Projecting them onto n isolates the normal component of the bend. II still uses the original parameter coordinates; it is not ready for an ordinary eigenvalue calculation.
</td></tr>
<tr><th align="left">03 · Change to a unit, perpendicular basis</th></tr>
<tr><td>
<pre>e = Xu / |Xu|
b = e · Xv
f = unit(Xv − b e)

J = [ e  f ] R
R = [ a  b ]       a = |Xu|
    [ 0  c ]       c = |Xv − b e|

A = inverse(R)ᵀ II inverse(R)</pre>
Gram-Schmidt removes the component of Xv that points along Xu. The triangular change of basis then expresses the second form in physical orthonormal coordinates. For this example A is diagonal with entries +1 and −1. The actual implementation expands the transform into three scalar calculations instead of allocating matrices.
</td></tr>
<tr><th align="left">04 · Find the two bending directions</th></tr>
<tr><td>
<pre>A = [ x  y ]
    [ y  z ]

m = (x + z) / 2
r = hypot((x − z) / 2, y)
k1 = m + r
k2 = m − r
θ  = atan2(y, (x − z) / 2) / 2

d1 = e cos(θ) + f sin(θ)
d2 = n × d1</pre>
A symmetric two-by-two matrix has real eigenvalues and perpendicular eigenvectors. The half-angle selects the direction of the larger eigenvalue; the cross product constructs the second physical direction. No general matrix solver is needed. At equal eigenvalues the principal axes are not uniquely determined.
</td></tr>
</table>

Here is the corresponding part of [`Curvature.evaluate`](src/main/java/io/miguel/geometry/Curvature.java):

```java
double q = -b / a;
double x = L / a / a;
double y = (M + q * L) / a / c;
double z = (N + 2 * q * M + q * q * L) / c / c;
```

The three results are the independent entries of A. For the skewed saddle, a = 1, b = 2, c = 3. Substituting gives x = 1, y = 0 and z = −1. Diagonalizing II directly instead gives approximately 1.605551 and −5.605551. The latter values are artifacts of the coordinate system.

### Reproduce that difference

```sh
java -cp dist/app.jar docs/UsageStudy.java
```

```text
UV dot: 2.000000
Raw second-form eigenvalues: 1.605551, -5.605551
Principal values: 1.000000, -1.000000
Principal axes dot: 0.00
```

[Source of this experiment](docs/UsageStudy.java) · [Complete recorded output](docs/usage-study.txt)

## What to do with the result

<table>
<tr><th align="left">Directional measurement</th></tr>
<tr><td><pre>k(α) = k1 cos²(α) + k2 sin²(α)</pre>
Use this when a feature already has a proposed tangent orientation. Instead of differentiating the patch again, evaluate Euler's formula with the angle measured from d1 in radians. On the saddle the curvature at 0°, 30°, 45°, 60° and 90° is +1, +0.5, 0, −0.5 and −1, respectively. A zero at 45° is a local normal-curvature result, not proof of a straight path over the whole surface.</td></tr>
<tr><th align="left">Classify a surface region</th></tr>
<tr><td><pre>K = k1 × k2
H = (k1 + k2) / 2</pre>
K distinguishes same-sense bending from opposite-sense bending. H retains the sign of average bending relative to the chosen normal. An outward sphere of radius 2 returns k1 = k2 = −0.5 with this convention. Reversing the normal reverses signed curvatures, but not K.</td></tr>
</table>

![Torus curvature field](docs/plate-02-torus.svg)

On the supplied torus (major radius 3, minor radius 1), the exterior returns K = 0.25 and the interior K = −0.5. At v = π/2, one principal curvature is numerically zero. These are useful reference cases for a curvature-based region selection tool, without requiring different algorithms for each region.

## When only positions are available

`Surface.numerical(position, h)` estimates the derivatives from nine evaluations of the position function. For example:

```text
Xuu ≈ [ X(u+h,v) − 2X(u,v) + X(u−h,v) ] / h²
```

The purpose is to accept a parametric function when its derivatives are not supplied. It does not estimate derivatives from a disconnected cloud or an OBJ file. The caller chooses h and ensures all stencil points are in the domain.

![Finite difference error measured against the analytic sphere](docs/plate-03-step.svg)

The [recorded experiment](docs/finite-difference-study.csv) compares estimated principal values with the analytic sphere at u = 0.4, v = 0.3. The maximum error decreases from about 0.00125 at h = 0.1 to 7.68e−9 at h = 0.0001, then rises to 0.00743 at h = 0.0000001. Subtraction of nearly equal positions loses significant digits, and dividing by h² amplifies that error. The best tested step is specific to this example; it is not a library-wide recommendation.

```sh
java -cp dist/app.jar docs/GeometryStudy.java
```

## Use from Java

```java
import io.miguel.geometry.*;

Surface patch = Surface.numerical((u, v) -> {
    double x = u + 2*v;
    double y = 3*v;
    return new Vec3(x, y, (x*x - y*y)/2);
}, 0.001);

var r = Curvature.evaluate(patch.at(0, 0));
System.out.println(r.k1());
System.out.println(r.d1());
System.out.println(r.normalCurvature(Math.PI/4));
```

An analytic implementation can return `Surface.Jet(p,u,v,uu,uv,vv)` directly. The evaluator has no mutable shared state. Its work per sample is constant; a square grid of n by n samples needs quadratic time and output size. The CLI streams both exports.

Source: [Surface.java](src/main/java/io/miguel/geometry/Surface.java) defines the input; [Curvature.java](src/main/java/io/miguel/geometry/Curvature.java) solves the local problem; [Surfaces.java](src/main/java/io/miguel/geometry/Surfaces.java) contains reference patches; [Main.java](src/main/java/io/miguel/geometry/Main.java) implements the grid exporter.

## Limits to account for in a caller

The classifier uses 1e−9 times the largest absolute principal value as its zero tolerance. It is relative, not an absolute flatness threshold: two values of 1e−12 are still ELLIPTIC, as the example shows. Applications working in physical units should choose their own tolerance. The umbilic flag compares the half-gap between eigenvalues with the same relative scale; it does not guarantee stable axes near equality. The axes have no globally consistent sign. Degenerate and nearly collinear tangent bases are rejected; extreme magnitudes can still be numerically problematic.

Periodic seams are duplicated, sphere poles are excluded and the OBJ is not a watertight CAD solid. The exporter prevents replacement of existing output files, but failed writes may leave partial output. No mesh curvature estimation or adaptive remeshing is included.

## Build and reproduce

Java 17 or newer. Run `sh build.sh` or `build.bat` from the repository; the JAR is also supplied. Maven coordinates: `io.miguel.geometry:principal-curvature-engine:1.0.0`. Use `mvn install` to install locally. Maven and Windows execution have not been verified. The local axis diagram can be regenerated with `python docs/render_detail.py .`. The plots can be regenerated with `python docs/render_plates.py` (NumPy and Matplotlib are documentation dependencies only). The SVGs are plots of exported numerical data, not generated scene illustrations.

The companion sweep project currently shares Java package names and some class names. Keep the two JARs on separate classpaths unless their packages have been separated.

Reading: M. P. do Carmo, *Differential Geometry of Curves and Surfaces*, Dover, 2016 (first and second fundamental forms, normal curvature and principal directions). The implementation uses the orthonormal form of the generalized eigenvalue problem rather than a general eigensolver.
