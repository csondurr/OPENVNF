// OpenVNF-18G (FR4 — 3D-Printable Split Clamshell Handle, Strain Relief & Ferrite Housing
// Print 2x halves in PLA/PETG (0.2 mm layer height, 25% infill), fasten with 4x M2x10 screws + nuts.
// Houses: 2x orthogonal 0.80 mm FR4 blades + Fair-Rite 2643000801 Mat.43 ferrite chokes + SMA cable strain relief.

$fn = 48;

handle_len = 65;      // mm
handle_w   = 36;      // mm
handle_h   = 11;      // mm (one half)
pcb_t      = 0.90;    // 0.80 mm FR4 + 0.10 mm print clearance
ferrite_od = 7.6;     // Fair-Rite 2643000801 OD ~7.35 mm + clearance
ferrite_l  = 15.0;

module handle_half() {
    difference() {
        // Ergonomic outer body
        hull() {
            translate([0, 0, 0]) cylinder(h=handle_h, r=4);
            translate([handle_len, 0, 0]) cylinder(h=handle_h, r=4);
            translate([0, handle_w, 0]) cylinder(h=handle_h, r=4);
            translate([handle_len, handle_w, 0]) cylinder(h=handle_h, r=4);
        }
        // 0.80 mm PCB clamping pocket (front 30 mm)
        translate([-5, 4, -0.1])
            cube([35, 28.4, pcb_t/2 + 0.1]);
        // Orthogonal blade pocket (for HB-B)
        translate([-5, handle_w/2 - pcb_t/2, -0.1])
            cube([35, pcb_t, 6.0]);
        // Ferrite choke & SMA cable channels matching exact 9.0 mm uniform SMA pitch (x = 5, 14, 23 -> y_off = 9, 18, 27)
        for (y_off = [9, 18, 27]) {
            translate([30, y_off, 0])
                rotate([0, 90, 0])
                cylinder(h=ferrite_l, d=ferrite_od);
            // Coax cable strain-relief exit channel (3.8 mm dia)
            translate([44, y_off, 0])
                rotate([0, 90, 0])
                cylinder(h=25, d=3.8);
        }
        // 4x M2 mounting screw holes
        for (pos = [[10, 2], [10, handle_w-2], [55, 2], [55, handle_w-2]]) {
            translate([pos[0], pos[1], -1])
                cylinder(h=handle_h+2, d=2.3);
        }
    }
}

handle_half();
