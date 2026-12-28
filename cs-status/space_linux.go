package main

import "syscall"

// space gives size and used bytes of a file system
func space(p string) (int64, int64) {
	var s syscall.Statfs_t
	if syscall.Statfs(p, &s) != nil {
		return 0, 0
	}
	used := int64(s.Blocks-s.Bfree) * int64(s.Bsize)
	return used + int64(s.Bavail)*int64(s.Bsize), used
}
