package chessGameProject;

public class Position {
	private int row;
	private int column;
	private String square;
	public Position(String square) throws OutOfBoardException{// called after user enters square
		//column  first in array is 0 and first in chess i a =97
		int col=square.charAt(0)-97;
		//row first in array is 0 and in chess is 8
		int row=8-Integer.parseInt(square.substring(1));
		if(col<0||col>7||row<0||row>7)
			throw new OutOfBoardException("invalid Position");
		this.square= square;
		this.column= (col);
		this.row=(row);
	}
	public Position(int r, int c) {//called manually by program so won't put values for row and column
		row=r;
		column=c;
		square=String.valueOf((char)c+97)+(8-r);
	}
	public int getRow() {
		return row;
	}
	public int getColumn() {
		return column;
	}
	public boolean isSameSquare(Position p) {
		return this.row==p.row && this.column== p.column;
	}
	public boolean isSameSquare(int row, int col) {
		return this.row==row && this.column==col;
	}
	public String getSquare() {
		return square;
	}
}
