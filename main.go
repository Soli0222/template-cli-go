// Package main implements a CLI that reports its usage and version.
package main

import (
	"fmt"
	"io"
	"os"
)

var version = "dev"

func run(args []string, out io.Writer) error {
	if len(args) == 0 || (len(args) == 1 && args[0] == "--help") {
		_, err := fmt.Fprintln(out, "__APP_NAME__\nUsage: __APP_NAME__ [version|--help]")
		return err
	}
	if len(args) == 1 && args[0] == "version" {
		_, err := fmt.Fprintln(out, version)
		return err
	}
	return fmt.Errorf("unknown command; use --help")
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(2)
	}
}
