# point de départ : son dernier sol sûr dans le Nether, sinon 0 0
$execute if data storage rvn:ret n$(id).x store result storage rvn:tmp tri.x int 1 run data get storage rvn:ret n$(id).x
$execute if data storage rvn:ret n$(id).z store result storage rvn:tmp tri.z int 1 run data get storage rvn:ret n$(id).z
