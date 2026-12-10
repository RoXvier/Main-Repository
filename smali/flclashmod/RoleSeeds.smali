.class public final Lflclashmod/RoleSeeds;
.super Ljava/lang/Object;
.source "RoleSeeds.java"


# static fields
.field private static final DARK_SEED_INDEX:I = 0x8

.field private static final LIGHT_SEED_INDEX:I = 0x4


# direct methods
.method private constructor <init>()V
    .locals 0

    .prologue 
    .line 18
    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    .line 19
    return-void
.end method

.method public static apply(Landroid/content/res/Resources;[I)[I
    .locals 2

    .prologue 
    .line 22
    const/4 v0, 0x4

    const-string v1, "system_primary_light"

    invoke-static {p0, p1, v0, v1}, Lflclashmod/RoleSeeds;->put(Landroid/content/res/Resources;[IILjava/lang/String;)V

    .line 23
    const/16 v0, 0x8

    const-string v1, "system_primary_dark"

    invoke-static {p0, p1, v0, v1}, Lflclashmod/RoleSeeds;->put(Landroid/content/res/Resources;[IILjava/lang/String;)V

    .line 24
    return-object p1
.end method

.method private static put(Landroid/content/res/Resources;[IILjava/lang/String;)V
    .locals 2

    .prologue 
    .line 29
    if-eqz p0, :cond_0

    if-eqz p1, :cond_0

    :try_start_0
    array-length v0, p1

    if-lt p2, v0, :cond_1

    .line 40
    :cond_0
    :goto_0
    return-void

    .line 33
    :cond_1
    const-string v0, "color"

    const-string v1, "android"

    invoke-virtual {p0, p3, v0, v1}, Landroid/content/res/Resources;->getIdentifier(Ljava/lang/String;Ljava/lang/String;Ljava/lang/String;)I

    move-result v0

    .line 34
    if-eqz v0, :cond_0

    .line 35
    const/4 v1, 0x0

    invoke-virtual {p0, v0, v1}, Landroid/content/res/Resources;->getColor(ILandroid/content/res/Resources$Theme;)I

    move-result v0

    aput v0, p1, p2

    :try_end_0
    .catch Ljava/lang/RuntimeException; {:try_start_0 .. :try_end_0} :catch_0

    goto :goto_0

    .line 37
    :catch_0
    move-exception v0

    goto :goto_0
.end method
